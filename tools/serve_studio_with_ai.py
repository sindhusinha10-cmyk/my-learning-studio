"""
Studio Server with AI RAG API Bridge
Serves repository static files on port 8092 and provides:
- POST /api/query-rag : RAG search over textbook vault + OpenRouter with free model fallback
- GET /api/latest-workspace : retrieves the latest session from _temp/ai_workspaces/
"""

import http.server
import socketserver
import json
import os
import sys

# Ensure tools directory is in sys.path
sys.path.insert(0, os.path.dirname(__file__))
import ai_rag_service

PORT = 8092
HOST = '127.0.0.1'

class StudioAIHandler(http.server.SimpleHTTPRequestHandler):
    def end_headers(self):
        # Enable CORS
        self.send_header('Access-Control-Allow-Origin', '*')
        self.send_header('Access-Control-Allow-Methods', 'GET, POST, OPTIONS')
        self.send_header('Access-Control-Allow-Headers', 'Content-Type')
        super().end_headers()

    def do_OPTIONS(self):
        self.send_response(200)
        self.end_headers()

    def do_POST(self):
        if self.path == '/api/query-rag':
            content_length = int(self.headers.get('Content-Length', 0))
            body = self.rfile.read(content_length).decode('utf-8')
            try:
                data = json.loads(body)
                prompt = data.get('prompt', '')
                atom_context = data.get('atomContext', '')
                preferred_model = data.get('preferredModel', None)

                # Query RAG
                result = ai_rag_service.query_rag(prompt, atom_context)
                
                self.send_response(200)
                self.send_header('Content-Type', 'application/json; charset=utf-8')
                self.end_headers()
                self.wfile.write(json.dumps(result).encode('utf-8'))
            except Exception as e:
                self.send_response(500)
                self.send_header('Content-Type', 'application/json')
                self.end_headers()
                self.wfile.write(json.dumps({"error": str(e)}).encode('utf-8'))
            return

        super().do_POST()

    def do_GET(self):
        if self.path == '/api/latest-workspace':
            session = ai_rag_service.get_latest_workspace_session()
            self.send_response(200)
            self.send_header('Content-Type', 'application/json; charset=utf-8')
            self.end_headers()
            self.wfile.write(json.dumps(session or {}).encode('utf-8'))
            return

        super().do_GET()

def run_server():
    os.chdir(ai_rag_service.BASE_DIR)
    socketserver.ThreadingTCPServer.allow_reuse_address = True
    with socketserver.ThreadingTCPServer((HOST, PORT), StudioAIHandler) as httpd:
        print(f"StudyForge Studio + AI RAG server running at http://{HOST}:{PORT}/")
        httpd.serve_forever()

if __name__ == '__main__':
    run_server()

