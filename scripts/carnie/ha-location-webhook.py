#!/usr/bin/env python3
"""
Home Assistant Location Webhook Receiver.

Listens on localhost:18080 for POST requests containing location
transition data from Home Assistant automations. Logs each event
as a JSON line to ~/homeassistant/location-events.jsonl.

[CUSTOM] Carnie Mac Mini — LaunchAgent: com.carnie.ha-location-webhook
Recreated 2026-04-05 by Carnie (original script was deleted from disk
while the process was still running in memory).
"""

import json
import os
import sys
import signal
from datetime import datetime, timezone
from http.server import HTTPServer, BaseHTTPRequestHandler

HOST = "127.0.0.1"
PORT = 18080
LOG_DIR = os.path.expanduser("~/homeassistant")
LOG_FILE = os.path.join(LOG_DIR, "location-events.jsonl")


class LocationWebhookHandler(BaseHTTPRequestHandler):
    """Handle incoming location webhook POSTs."""

    def do_POST(self):
        """Accept POST on any path — HA may send to /, /webhook, etc."""
        content_length = int(self.headers.get("Content-Length", 0))
        if content_length > 0:
            body = self.rfile.read(content_length)
            try:
                payload = json.loads(body)
            except json.JSONDecodeError:
                payload = {"raw": body.decode("utf-8", errors="replace")}
        else:
            payload = {}

        event = {
            "timestamp": datetime.now(timezone.utc).isoformat(),
            "path": self.path,
            "payload": payload,
        }

        # Append to JSONL log
        try:
            with open(LOG_FILE, "a") as f:
                f.write(json.dumps(event) + "\n")
        except OSError as e:
            sys.stderr.write(f"Failed to write log: {e}\n")
            sys.stderr.flush()

        # Log to stdout for launchd capture
        print(json.dumps(event), flush=True)

        self.send_response(200)
        self.send_header("Content-Type", "application/json")
        self.end_headers()
        self.wfile.write(json.dumps({"status": "ok"}).encode())

    def do_GET(self):
        """Health check endpoint."""
        if self.path == "/health":
            self.send_response(200)
            self.send_header("Content-Type", "application/json")
            self.end_headers()
            self.wfile.write(json.dumps({"status": "healthy", "port": PORT}).encode())
        else:
            self.send_response(404)
            self.end_headers()

    def log_message(self, format, *args):
        """Suppress default stderr logging — we log structured JSON instead."""
        pass


def main():
    os.makedirs(LOG_DIR, exist_ok=True)

    server = HTTPServer((HOST, PORT), LocationWebhookHandler)
    print(f"Location webhook listening on {HOST}:{PORT}", flush=True)
    print(f"Logging events to {LOG_FILE}", flush=True)

    # Graceful shutdown on SIGTERM
    def handle_signal(signum, frame):
        print(f"Received signal {signum}, shutting down...", flush=True)
        server.shutdown()

    signal.signal(signal.SIGTERM, handle_signal)
    signal.signal(signal.SIGINT, handle_signal)

    try:
        server.serve_forever()
    except KeyboardInterrupt:
        pass
    finally:
        server.server_close()
        print("Server stopped.", flush=True)


if __name__ == "__main__":
    main()
