"""
Zero-dependency Python HTTP server for APSRTC Bus Assistance.
Serves the HTML/CSS/JS frontend and JSON REST APIs for live bus tracking,
bilingual (Telugu + English) Voice AI chat, missed-bus recovery, and
proactive agentic alert simulation.
"""

from __future__ import annotations

import json
import mimetypes
import os
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path
from typing import Any
from urllib.parse import parse_qs, urlparse

from ai_agent import handle_chat, load_dotenv_file
from apsrtc_info import get_apsrtc_info
from gtfs_connector import GTFSConnector
from simulation import BusSimulation

ROOT_DIR = Path(__file__).resolve().parent
STATIC_DIR = ROOT_DIR / "static"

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


class AppHandler(BaseHTTPRequestHandler):
    server_version = "APSRTC-Bus-Assistance/1.0"

    def log_message(self, format: str, *args: Any) -> None:
        # Keep console output crisp and readable
        print(f"[APSRTC] {self.address_string()} - {format % args}")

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

    def _serve_static(self, rel_path: str) -> None:
        if rel_path in ("", "/"):
            rel_path = "index.html"
        target = (STATIC_DIR / rel_path.lstrip("/")).resolve()
        if not str(target).startswith(str(STATIC_DIR.resolve())) or not target.is_file():
            self._send_json({"error": "Not found"}, status=404)
            return

        content_type, _ = mimetypes.guess_type(str(target))
        if not content_type:
            content_type = "application/octet-stream"
        if content_type.startswith("text/") or content_type in ("application/javascript", "application/json"):
            content_type += "; charset=utf-8"

        data = target.read_bytes()
        self.send_response(200)
        self.send_header("Content-Type", content_type)
        self.send_header("Content-Length", str(len(data)))
        self.end_headers()
        self.wfile.write(data)

    def do_GET(self) -> None:
        parsed = urlparse(self.path)
        path = parsed.path
        qs = parse_qs(parsed.query)

        if path == "/api/health":
            has_key = bool(os.environ.get("GEMINI_API_KEY", "").strip())
            model = os.environ.get("GEMINI_MODEL", "gemini-3.8-flash").strip() or "gemini-3.8-flash"
            self._send_json({
                "status": "ok",
                "ai_mode": f"Gemini API ({model})" if has_key else "Built-in Bilingual Agent",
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

        self._serve_static(path)

    def do_POST(self) -> None:
        parsed = urlparse(self.path)
        path = parsed.path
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

        self._send_json({"error": "Not found"}, status=404)


def main() -> None:
    port = int(os.environ.get("PORT", "8000"))
    server = ThreadingHTTPServer(("0.0.0.0", port), AppHandler)
    has_key = bool(os.environ.get("GEMINI_API_KEY", "").strip())
    mode = "Gemini API" if has_key else "Built-in Bilingual Agent (add GEMINI_API_KEY in .env to upgrade)"
    print("=" * 60)
    print("  APSRTC Bus Assistance Server")
    print(f"  URL:     http://localhost:{port}")
    print(f"  AI Mode: {mode}")
    print("=" * 60)
    try:
        server.serve_forever()
    except KeyboardInterrupt:
        print("\nShutting down server...")
        server.server_close()


if __name__ == "__main__":
    main()
