from optimise import solve,scenario
import server, tempfile
from pathlib import Path
cases=[('no stock',0,0,0),('no stock full budget',0,230,5),('zero budget paid stock',5,0,0),('abundant free stock',30,0,5)]
for name,m,budget,expected in cases:
 d={'students':[dict(id=i,size='M',budget=budget) for i in range(5)],'items':[dict(id=i,type=i%3,size='M',price=0 if m==30 else 10) for i in range(m)]}
 r=solve(d);assert r['affordable']==expected and r['optimal'];print(name, 'PASS',r['affordable'])
d={'students':[dict(id=0,size='S',budget=0)],'items':[dict(id=i,type=i,size='L',price=0) for i in range(3)]};assert solve(d)['borrowed']==0;print('wrong size PASS')
with tempfile.TemporaryDirectory() as t:
 server.DB=Path(t)/'db';d=scenario(n=20,m=12)['data'];d.update(start='2027-02-01',end='2027-02-07');d['items'][0]['size']='S' if d['items'][0]['size']!='S' else 'M';assert server.dispatch('/optimise',d)[0]==400;print('catalog tampering PASS')
