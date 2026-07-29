import functools
import http.server
import socketserver
import sys

port = int(sys.argv[1])
directory = sys.argv[2]
handler = functools.partial(http.server.SimpleHTTPRequestHandler, directory=directory)
with socketserver.TCPServer(("", port), handler) as httpd:
    httpd.serve_forever()
