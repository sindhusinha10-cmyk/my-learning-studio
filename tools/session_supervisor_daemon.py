"""
Autonomous Session Supervisor & Chat Orchestration Engine
- Continuous health monitoring for all local & remote AI worker sessions
- REST / CLI API to drop targeted messages, analyze commits, spawn new sessions
- Fallback recovery: detects errors, switches working session, or creates new chat
- Git-backed coordination across DeepAI, Kilo, Legion, and Chief
"""

import sys, os, time, json, subprocess, argparse
from http.server import HTTPServer, BaseHTTPRequestHandler
import urllib.parse

from tools.chat_message import list_targets, paste_to_window, setup_desktop

PORT = 8990

class SupervisorAPIHandler(BaseHTTPRequestHandler):
    def _send_response(self, code, data):
        self.send_response(code)
        self.send_header('Content-Type', 'application/json')
        self.end_headers()
        self.wfile.write(json.dumps(data, indent=2).encode('utf-8'))

    def do_GET(self):
        parsed = urllib.parse.urlparse(self.path)
        if parsed.path == '/status':
            targets = list_targets()
            self._send_response(200, {
                "status": "HEALTHY",
                "active_targets": targets,
                "timestamp": time.time()
            })
        elif parsed.path == '/list':
            targets = list_targets()
            self._send_response(200, {"targets": targets})
        else:
            self._send_response(404, {"error": "Not found"})

    def do_POST(self):
        parsed = urllib.parse.urlparse(self.path)
        length = int(self.headers.get('content-length', 0))
        body = self.rfile.read(length).decode('utf-8')
        try:
            payload = json.loads(body) if body else {}
        except Exception as e:
            self._send_response(400, {"error": f"Invalid JSON: {e}"})
            return

        if parsed.path == '/drop-message':
            target_tag = payload.get('target', 'deepai')
            hwnd = payload.get('hwnd')
            message = payload.get('message', '')
            send = payload.get('send', False)
            delivery_id = payload.get('delivery_id', f"AUTO-{int(time.time())}")

            targets = list_targets()
            if hwnd:
                matched = [t for t in targets if t['hwnd'] == hwnd]
            else:
                matched = [t for t in targets if t['tag'] == target_tag]

            if not matched:
                self._send_response(404, {"error": f"Target {target_tag} (HWND {hwnd}) not found on desktop"})
                return

            chosen = matched[0]
            paste_to_window(chosen['hwnd'], message, send=send)
            self._send_response(200, {
                "status": "DELIVERED" if send else "DRAFTED",
                "hwnd": chosen['hwnd'],
                "target": chosen['tag'],
                "delivery_id": delivery_id
            })

        elif parsed.path == '/onboard-rakesh':
            # Profile Rakesh: analyze commits from researcher2 and chief, understand architecture, send mail
            prompt = (
                "You are assigned the profile: DeepAI Rakesh (AVD-CLOUD-04).\n\n"
                "1. Analyze recent commits from researcher2 and chief on arena/deepai-master-factory.\n"
                "2. Review the core architecture: Claude/Kimi multi-phase (P0-P16), R2 audit gates, and Chief orchestration.\n"
                "3. Write your understanding document to: work/reports/RAKESH-ARCHITECTURE-UNDERSTANDING.md.\n"
                "4. Send a formal greeting and mail to Chief with your document path.\n"
                "5. Then wait for Chief instructions on how to hibernate safely.\n"
            )
            targets = list_targets()
            deepai_targets = [t for t in targets if t['tag'] == 'deepai']
            if not deepai_targets:
                self._send_response(503, {"error": "No DeepAI window available to onboard Rakesh"})
                return

            # Target the first or designated deepai window
            chosen = deepai_targets[0]
            paste_to_window(chosen['hwnd'], prompt, send=True)
            self._send_response(200, {
                "status": "ONBOARDING_DISPATCHED",
                "profile": "Rakesh (AVD-CLOUD-04)",
                "target_hwnd": chosen['hwnd']
            })
        else:
            self._send_response(404, {"error": "Unknown endpoint"})

def run_server():
    server = HTTPServer(('127.0.0.1', PORT), SupervisorAPIHandler)
    print(f"[Session Supervisor API] Running on http://127.0.0.1:{PORT}")
    server.serve_forever()

if __name__ == "__main__":
    run_server()
