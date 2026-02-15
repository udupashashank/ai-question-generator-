#!/usr/bin/env python3
"""Minimal HTTP server test."""
import http.server
import socketserver
import sys

PORT = 8888

try:
    Handler = http.server.SimpleHTTPRequestHandler
    with socketserver.TCPServer(("", PORT), Handler) as httpd:
        print(f"[INFO] Server started on port {PORT}")
        print(f"[INFO] Serving on http://127.0.0.1:{PORT}")
        print("[INFO] Press CTRL+C to stop")
        httpd.serve_forever()
except Exception as e:
    print(f"[ERROR] Could not start server: {e}")
    sys.exit(1)
