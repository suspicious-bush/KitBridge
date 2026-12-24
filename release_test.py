import tempfile,threading,json,urllib.request,urllib.error
from pathlib import Path
import server
with tempfile.TemporaryDirectory() as t:
 server.DB=Path(t)/'test.sqlite'
 http=server.ThreadingHTTPServer(('127.0.0.1',0),server.Handler)
 thread=threading.Thread(target=http.serve_forever,daemon=True);thread.start()
 base='http://127.0.0.1:'+str(http.server_port)
 def call(path,data):
  req=urllib.request.Request(base+path,data=json.dumps(data).encode(),headers={'Content-Type':'application/json'})
  try:
   with urllib.request.urlopen(req) as r:return r.status,json.load(r)
  except urllib.error.HTTPError as e:return e.code,json.load(e)
 try:
  with urllib.request.urlopen(base) as r:
   html=r.read().decode();assert 'Download student plans' in html;assert r.headers['X-Content-Type-Options']=='nosniff'
  booking=dict(items=[0],start='2027-02-01',end='2027-02-07')
  assert call('/reserve',booking)[0]==200
  assert call('/release',dict(item=0,start='2027-02-01',end='2027-02-06'))[0]==404
  assert call('/reserve',booking)[0]==409
  assert call('/release',dict(item=0,start='2027-02-01',end='2027-02-07'))==(200,{'released':1})
  assert call('/reserve',booking)[0]==200
  assert call('/release',dict(item=999,start='2027-02-01',end='2027-02-07'))[0]==400
  print('PASS real HTTP: page, headers, exact-date cancellation, conflict protection, rebooking and invalid item rejection')
 finally:http.shutdown();http.server_close()
