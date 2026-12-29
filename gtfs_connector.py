"""
Zero-dependency GTFS & GTFS-Realtime connector for APSRTC Bus Assistance.
Supports:
- Inspecting a local static GTFS .zip file (stops.txt, routes.txt, trips.txt)
- Polling an authorized JSON VehiclePositions feed URL
- Graceful fallback to the built-in simulated APSRTC fleet
"""

from __future__ import annotations

import csv
import io
import json
import os
import threading
import time
import urllib.error
import urllib.request
import zipfile
from pathlib import Path
from typing import Any


class GTFSConnector:
    """Thread-safe connector ready to accept real GTFS / GTFS-RT feeds."""

    def __init__(self) -> None:
        self._lock = threading.Lock()
        self.mode: str = "simulated"  # simulated | gtfs_rt_json
        self.gtfs_rt_url: str = os.environ.get("GTFS_RT_URL", "").strip()
        self.gtfs_static_path: str = os.environ.get("GTFS_STATIC_ZIP", "").strip()
        self.last_sync: str | None = None
        self.last_error: str | None = None
        self.static_summary: dict[str, int] | None = None
        self.live_vehicles: list[dict[str, Any]] = []

        if self.gtfs_static_path:
            self.load_static_zip(self.gtfs_static_path)

    def get_status(self) -> dict[str, Any]:
        with self._lock:
            return {
                "mode": self.mode,
                "gtfs_rt_url": self.gtfs_rt_url,
                "gtfs_static_path": self.gtfs_static_path,
                "last_sync": self.last_sync,
                "last_error": self.last_error,
                "static_summary": self.static_summary,
                "live_vehicle_count": len(self.live_vehicles),
            }

    def configure(self, gtfs_rt_url: str = "", gtfs_static_path: str = "", mode: str = "auto") -> dict[str, Any]:
        with self._lock:
            self.gtfs_rt_url = (gtfs_rt_url or "").strip()
            self.gtfs_static_path = (gtfs_static_path or "").strip()
            self.last_error = None
            if mode == "simulated" or (not self.gtfs_rt_url and not self.gtfs_static_path):
                self.mode = "simulated"
                self.live_vehicles = []
                self.last_sync = time.strftime("%H:%M:%S")

        if self.gtfs_static_path:
            self.load_static_zip(self.gtfs_static_path)
        if self.gtfs_rt_url and mode != "simulated":
            self.sync_realtime_json()
        return self.get_status()

    def load_static_zip(self, zip_path: str) -> dict[str, Any]:
        path = Path(zip_path)
        if not path.is_file():
            with self._lock:
                self.last_error = f"Static GTFS ZIP not found: {zip_path}"
                self.static_summary = None
            return self.get_status()

        try:
            counts: dict[str, int] = {}
            with zipfile.ZipFile(path, "r") as zf:
                names = set(zf.namelist())
                for fname in ("stops.txt", "routes.txt", "trips.txt"):
                    if fname in names:
                        with zf.open(fname) as fh:
                            reader = csv.reader(io.TextIOWrapper(fh, encoding="utf-8-sig"))
                            row_count = max(sum(1 for _ in reader) - 1, 0)
                            counts[fname.replace(".txt", "")] = row_count
            with self._lock:
                self.static_summary = counts
                self.last_sync = time.strftime("%H:%M:%S")
                self.last_error = None
        except (OSError, zipfile.BadZipFile, UnicodeDecodeError) as exc:
            with self._lock:
                self.last_error = f"Failed to read GTFS ZIP: {exc}"
                self.static_summary = None
        return self.get_status()

    def sync_realtime_json(self) -> dict[str, Any]:
        with self._lock:
            url = self.gtfs_rt_url
        if not url:
            with self._lock:
                self.last_error = "No GTFS-RT URL configured."
                self.mode = "simulated"
            return self.get_status()

        req = urllib.request.Request(url, headers={"User-Agent": "APSRTC-Bus-Assistance/1.0"})
        try:
            with urllib.request.urlopen(req, timeout=8) as resp:
                raw = resp.read()
            payload = json.loads(raw.decode("utf-8"))
            entities = payload.get("entity") or payload.get("entities") or payload.get("vehicles") or []
            parsed: list[dict[str, Any]] = []
            for item in entities[:200]:
                veh = item.get("vehicle", item) if isinstance(item, dict) else {}
                pos = veh.get("position", {}) if isinstance(veh, dict) else {}
                lat = pos.get("latitude", veh.get("lat"))
                lng = pos.get("longitude", veh.get("lng"))
                if lat is None or lng is None:
                    continue
                vid = (
                    (veh.get("vehicle") or {}).get("id")
                    if isinstance(veh.get("vehicle"), dict)
                    else veh.get("id")
                ) or item.get("id") or f"GTFS-{len(parsed)+1}"
                trip = veh.get("trip", {}) if isinstance(veh.get("trip"), dict) else {}
                parsed.append({
                    "id": str(vid),
                    "route_code": str(trip.get("route_id") or veh.get("route_code") or "GTFS"),
                    "lat": float(lat),
                    "lng": float(lng),
                    "bearing": pos.get("bearing"),
                    "speed": pos.get("speed"),
                })
            with self._lock:
                self.live_vehicles = parsed
                self.mode = "gtfs_rt_json" if parsed else "simulated"
                self.last_sync = time.strftime("%H:%M:%S")
                self.last_error = None if parsed else "Feed responded but contained 0 vehicle positions (JSON format expected)."
        except (urllib.error.URLError, urllib.error.HTTPError, ValueError, UnicodeDecodeError, TimeoutError) as exc:
            with self._lock:
                self.last_error = f"GTFS-RT sync failed ({exc}). Staying on simulated live fleet."
                self.mode = "simulated"
                self.last_sync = time.strftime("%H:%M:%S")
        return self.get_status()
