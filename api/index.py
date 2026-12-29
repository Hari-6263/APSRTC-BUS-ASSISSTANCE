"""
Vercel Python Serverless Function entrypoint for APSRTC Bus Assistance.
Handles all /api/* routes while reusing the existing simulation, multilingual
Voice AI agent, official APSRTC info, and GTFS connector modules.
"""

from __future__ import annotations

import json
import os
import sys
from http.server import BaseHTTPRequestHandler
from pathlib import Path
from typing import Any
from urllib.parse import parse_qs, urlparse

ROOT_DIR = Path(__file__).resolve().parent.parent
if str(ROOT_DIR) not in sys.path:
    sys.path.insert(0, str(ROOT_DIR))

from ai_agent import handle_chat, load_dotenv_file
from apsrtc_info import get_apsrtc_info
from gtfs_connector import GTFSConnector
from simulation import BusSimulation

load_dotenv_file(ROOT_DIR / ".env")
SIM = BusSimulation()
GTFS = GTFSConnector()


def _parse_float(value: str | None) -> float | None:
    if value is None or value == "":
        return None
    try:
        return float(value)
    except ValueError:
        return None


class handler(BaseHTTPRequestHandler):
    def _send_json(self, payload: dict[str, Any], status: int = 200) -> None:
        data = json.dumps(payload, ensure_ascii=False).encode("utf-8")
        self.send_response(status)
        self.send_header("Content-Type", "application/json; charset=utf-8")
        self.send_header("Content-Length", str(len(data)))
        self.send_header("Cache-Control", "no-store")
        self.end_headers()
        self.wfile.write(data)

    def _read_json(self) -> dict[str, Any]:
        length = int(self.headers.get("Content-Length", "0") or "0")
        if length <= 0:
            return {}
        raw = self.rfile.read(length).decode("utf-8")
        try:
            return json.loads(raw)
        except json.JSONDecodeError:
            return {}

    def do_GET(self) -> None:
        parsed = urlparse(self.path)
        path = parsed.path.rstrip("/") or "/"
        qs = parse_qs(parsed.query)

        if path in ("/api/health", "/api", "/api/index.py"):
            has_key = bool(os.environ.get("GEMINI_API_KEY", "").strip())
            model = os.environ.get("GEMINI_MODEL", "gemini-3.8-flash").strip() or "gemini-3.8-flash"
            self._send_json({
                "status": "ok",
                "platform": "vercel-serverless",
                "ai_mode": f"Gemini API ({model})" if has_key else "Built-in Multilingual Agent",
                "gemini_configured": has_key,
            })
            return

        if path == "/api/info":
            self._send_json(get_apsrtc_info())
            return

        if path == "/api/gtfs/status":
            self._send_json(GTFS.get_status())
            return

        if path == "/api/state":
            city = qs.get("city", ["all"])[0]
            lat = _parse_float(qs.get("lat", [None])[0])
            lng = _parse_float(qs.get("lng", [None])[0])
            self._send_json(SIM.get_state(city=city, lat=lat, lng=lng))
            return

        self._send_json({"error": "Not found", "path": path}, status=404)

    def do_POST(self) -> None:
        parsed = urlparse(self.path)
        path = parsed.path.rstrip("/")
        body = self._read_json()

        if path == "/api/chat":
            message = str(body.get("message", "")).strip()
            if not message:
                self._send_json({"error": "Message is required"}, status=400)
                return
            result = handle_chat(
                SIM,
                message=message,
                preferred_lang=str(body.get("language", "en")),
                city=body.get("city"),
                lat=_parse_float(str(body["lat"])) if body.get("lat") is not None else None,
                lng=_parse_float(str(body["lng"])) if body.get("lng") is not None else None,
                tracked_bus_id=body.get("trackedBusId"),
            )
            self._send_json(result)
            return

        if path == "/api/missed":
            res = SIM.find_next_bus(
                bus_id=body.get("busId"),
                route_id=body.get("routeId"),
                city=body.get("city"),
            )
            self._send_json(res)
            return

        if path == "/api/gtfs/config":
            status_payload = GTFS.configure(
                gtfs_rt_url=str(body.get("gtfs_rt_url", "")),
                gtfs_static_path=str(body.get("gtfs_static_path", "")),
                mode=str(body.get("mode", "auto")),
            )
            self._send_json(status_payload)
            return

        if path == "/api/simulate":
            event = str(body.get("event", "")).strip()
            res = SIM.trigger_event(event=event, bus_id=body.get("busId"))
            status = 200 if res.get("ok") else 400
            self._send_json(res, status=status)
            return

        self._send_json({"error": "Not found", "path": path}, status=404)
