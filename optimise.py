"""Exact lexicographic allocation via mixed integer programming (synthetic data)."""
import json, subprocess
from pathlib import Path
import numpy as np
from scipy.optimize import milp, Bounds, LinearConstraint
from scipy.sparse import lil_matrix
RETAIL=[100,80,50]
def solve(d):
 s=d['students']; items=d['items']; n=len(s); m=len(items)
 # Group identical stock by category, size and price to reduce symmetry.
 groups={}
 for i in items: groups.setdefault((i['type'],i['size'],i['price']),[]).append(i['id'])
 keys=list(groups); edges=[(a,b) for a,u in enumerate(s) for b,k in enumerate(keys) if u['size']==k[1]]
 E=len(edges); A=lil_matrix((len(keys)+4*n,E+n)); upper=np.r_[[len(groups[k]) for k in keys],np.ones(3*n),[u['budget'] for u in s]]; lower=np.full(len(upper),-np.inf)
 savings=np.array([RETAIL[keys[b][0]]-keys[b][2] for a,b in edges]);
 for j,(a,b) in enumerate(edges):
  A[b,j]=1; A[len(keys)+3*a+keys[b][0],j]=1; A[len(keys)+3*n+a,j]=-savings[j]
 for a in range(n): A[len(keys)+3*n+a,E+a]=230
 # 230 - savings <= budget + 230*(1-y), equivalently 230*y - savings <= budget.
 weight=230*n+1; c=np.r_[-savings,-np.full(n,weight)]
 r=milp(c,integrality=np.ones(E+n),bounds=Bounds(0,1),constraints=LinearConstraint(A.tocsr(),lower,upper),options={'time_limit':20})
 if r.x is None: raise RuntimeError(r.message)
 rows=[dict(u,cost=230,borrowed=[]) for u in s]; used=set()
 for j,(a,b) in enumerate(edges):
  if r.x[j]>.5:
   k=keys[b]; ident=groups[k].pop(); assert ident not in used; used.add(ident); rows[a]['cost']-=int(savings[j]); rows[a]['borrowed'].append(dict(id=ident,type=k[0],size=k[1],price=k[2]))
 for row in rows: assert len({i['type'] for i in row['borrowed']})==len(row['borrowed']) and all(i['size']==row['size'] for i in row['borrowed'])
 return dict(affordable=sum(u['cost']<=u['budget'] for u in rows),savings=sum(230-u['cost'] for u in rows),borrowed=len(used),optimal=r.status==0,rows=rows)
def scenario(seed=42,n=100,m=65):
 return json.loads(subprocess.check_output(['node','-e',f'const a=require("./app.js");const d=a.scenario({n},{m},{seed});console.log(JSON.stringify({{data:d,baseline:Object.fromEntries(["first","cost","fair"].map(k=>[k,a.allocate(d,k)]))}}))'],cwd=Path(__file__).parent))
if __name__=='__main__':
 d=scenario(); result=solve(d['data']); report={**d['baseline'],'exact':result}; Path(__file__).with_name('results.json').write_text(json.dumps(report)); print(json.dumps({k:{a:b for a,b in v.items() if a!='rows'} for k,v in report.items()},indent=2))
