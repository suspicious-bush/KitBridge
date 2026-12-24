"""Run locally with: python launch.py. No network services or accounts required."""
import shutil,sys,webbrowser
from threading import Timer
if not shutil.which('node'):
 sys.exit('Node.js is missing. Install Node.js, reopen the terminal, then run this again.')
try:
 import scipy,numpy
except ImportError:
 sys.exit('Install Python dependencies first: python -m pip install -r requirements.txt')
import server
try:
 http=server.ThreadingHTTPServer(('127.0.0.1',5000),server.Handler)
except OSError:
 sys.exit('Port 5000 is already in use. Stop the other KitBridge window and try again.')
print('KitBridge: http://127.0.0.1:5000 — keep this window open. Ctrl+C to stop.')
Timer(0.8,lambda:webbrowser.open('http://127.0.0.1:5000')).start()
try:http.serve_forever()
except KeyboardInterrupt:pass
finally:http.server_close()
