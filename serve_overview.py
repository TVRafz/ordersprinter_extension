#!./venv/bin/python
"""
    Ordersprinter extension
    author: Tim Wisotzki
    version: 0.0.1 (pre alpha)
    date: 28.09.2025
"""

import http.server
import socketserver


# Port on which the overview-page is served
PORT = 8000


# function to serve the "index.html" page at same directory
def serve_page(port):
    Handler = http.server.SimpleHTTPRequestHandler
    with socketserver.TCPServer(("", port), Handler) as httpd:
        print(f"serving page at http://localhost:{port}")
        httpd.serve_forever()


if __name__=="__main__":
    serve_page(PORT)
