from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path
from datetime import date
import sqlite3,json,subprocess
from threading import BoundedSemaphore
SOLVER_SLOT=BoundedSemaphore(1)
from optimise import solve,scenario
ROOT=Path(__file__).parent
DB=ROOT/'reservations.sqlite'
DATA=scenario(n=20,m=12)['data']
CATALOG={i['id']:i for i in DATA['items']}
KNOWN=set(CATALOG)
def connect():
 c=sqlite3.connect(DB,timeout=10); c.execute('CREATE TABLE IF NOT EXISTS reservations (item INTEGER,start TEXT,end TEXT)'); return c
def dates(d):
 a,b=date.fromisoformat(d['start']),date.fromisoformat(d['end']); assert a<=b; return a.isoformat(),b.isoformat()
def dispatch(path,d=None):
 try:
  if path=='/scenario': return 200,DATA
  if path=='/reservations':
   with connect() as c: return 200,[dict(item=i,start=a,end=b) for i,a,b in c.execute('SELECT item,start,end FROM reservations')]
  a,b=dates(d)
  if path=='/optimise':
   students,items=d['students'],d['items']; assert 1<=len(students)<=100 and len(items)<=500
   for rows in (students,items): assert len({r['id'] for r in rows})==len(rows) and all(type(r['id']) is int and r['size'] in ['S','M','L'] for r in rows)
   assert all(type(s['budget']) is int and 0<=s['budget']<=10000 for s in students)
   assert all(i['id'] in KNOWN and type(i['type']) is int and 0<=i['type']<3 and type(i['price']) is int and 0<=i['price']<=[100,80,50][i['type']] for i in items)
   with connect() as c: blocked={r[0] for r in c.execute('SELECT item FROM reservations WHERE start<=? AND end>=?',(b,a))}
   available=dict(students=students,items=[i for i in items if i['id'] not in blocked])
   assert all((i['type'],i['size'])==(CATALOG[i['id']]['type'],CATALOG[i['id']]['size']) for i in items)
   with SOLVER_SLOT: result=solve(available)
   result['comparison']=json.loads(subprocess.check_output(['node','-e', 'const a=require("./app.js");const d=JSON.parse(require("fs").readFileSync(0,"utf8"));console.log(JSON.stringify(Object.fromEntries(["first","cost","fair"].map(k=>{const {rows,...v}=a.allocate(d,k);return [k,v]}))))'],input=json.dumps(available).encode(),cwd=ROOT))
   return 200,result
  if path=='/release':
   ident=d['item']; assert type(ident) is int and ident in KNOWN
   with connect() as c:
    cur=c.execute('DELETE FROM reservations WHERE item=? AND start=? AND end=?',(ident,a,b))
    count=cur.rowcount
   return (200,{'released':count}) if count else (404,{'error':'Booking no longer exists'})
  if path=='/reserve':
   ids=d['items']; assert ids and all(type(i) is int and i in KNOWN for i in ids) and len(set(ids))==len(ids)
   with connect() as c:
    c.execute('BEGIN IMMEDIATE'); blocked={r[0] for r in c.execute('SELECT item FROM reservations WHERE start<=? AND end>=?',(b,a))}
    if blocked.intersection(ids): return 409,{'error':'Equipment already reserved for overlapping dates'}
    c.executemany('INSERT INTO reservations VALUES (?,?,?)',[(i,a,b) for i in ids])
   return 200,{'reserved':len(ids)}
  return 404,{'error':'Not found'}
 except (ValueError,KeyError,TypeError,AssertionError): return 400,{'error':'Invalid dates or inventory data'}
class Handler(BaseHTTPRequestHandler):
 def reply(self,status,body,kind='application/json'):
  self.send_response(status);self.send_header('Content-Type',kind);self.send_header('X-Content-Type-Options','nosniff');self.send_header('X-Frame-Options','DENY');self.send_header('Cache-Control','no-store');self.send_header('Content-Length',str(len(body)));self.end_headers();self.wfile.write(body)
 def do_GET(self):
  if self.path=='/': return self.reply(200,(ROOT/'index.html').read_bytes(),'text/html; charset=utf-8')
  if self.path not in ['/scenario','/reservations']: return self.reply(404,b'{}')
  s,v=dispatch(self.path);self.reply(s,json.dumps(v).encode())
 def do_POST(self):
  try:
   assert self.headers.get('Content-Type','').split(';')[0]=='application/json';n=int(self.headers.get('Content-Length','0'));assert 0<n<=1000000;d=json.loads(self.rfile.read(n));s,v=dispatch(self.path,d)
  except (ValueError,AssertionError): s,v=400,{'error':'Invalid request'}
  except Exception: s,v=500,{'error':'Solver or storage unavailable'}
  self.reply(s,json.dumps(v).encode())
if __name__=='__main__': ThreadingHTTPServer(('127.0.0.1',5000),Handler).serve_forever()
