#!/usr/bin/env python3
import http.server, socketserver, webbrowser, os
os.chdir(os.path.dirname(os.path.abspath(__file__)))
PORT=8765
Handler=http.server.SimpleHTTPRequestHandler
with socketserver.TCPServer(("", PORT), Handler) as httpd:
    url=f"http://127.0.0.1:{PORT}/index.html"
    print("Mensah Omni Panel:", url)
    webbrowser.open(url)
    httpd.serve_forever()
