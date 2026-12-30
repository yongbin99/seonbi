#!/usr/bin/env python3
"""Start Hanyang 1800 on this computer: python3 serve.py [port], then open the address it prints."""
import functools, http.server, os, sys
class H(http.server.SimpleHTTPRequestHandler):
    extensions_map = {**http.server.SimpleHTTPRequestHandler.extensions_map, '.js': 'text/javascript', '.webp': 'image/webp', '.json': 'application/json'}
    def log_message(self, *a): pass
port = int(sys.argv[1]) if len(sys.argv) > 1 else 8000
root = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'jongno')
print(f'Hanyang 1800: http://localhost:{port}  (Ctrl+C to stop)', flush=True)
try: http.server.ThreadingHTTPServer(('127.0.0.1', port), functools.partial(H, directory=root)).serve_forever()
except KeyboardInterrupt: pass
