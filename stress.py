from optimise import scenario,solve
import json
out=[]
for seed in range(10):
 d=scenario(seed=seed,n=25,m=8+seed%5); r=solve(d['data']); ids=[i['id'] for s in r['rows'] for i in s['borrowed']]; assert len(ids)==len(set(ids)); assert r['affordable']>=max(v['affordable'] for v in d['baseline'].values()); assert all(s['cost']==230-sum([100,80,50][i['type']]-i['price'] for i in s['borrowed']) for s in r['rows']);out.append(dict(seed=seed,optimal=r['optimal'],first=d['baseline']['first']['affordable'],exact=r['affordable']))
print(json.dumps(out,indent=2));print('Totals',sum(x['first'] for x in out),sum(x['exact'] for x in out),sum(x['optimal'] for x in out))
