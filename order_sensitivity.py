from optimise import scenario,solve
import json,subprocess,random
from pathlib import Path
records=[]
for seed in range(10):
 d=scenario(seed=seed,n=25,m=8+seed%5)['data']; best=solve(d);counts=[];rng=random.Random(seed)
 for repeat in range(30):
  rng.shuffle(d['students']);rng.shuffle(d['items'])
  counts.append(json.loads(subprocess.check_output(['node','-e','const a=require("./app.js");const d=JSON.parse(require("fs").readFileSync(0,"utf8"));console.log(a.allocate(d,"first").affordable)'],input=json.dumps(d).encode())))
 assert max(counts)<=best['affordable']
 records.append(dict(seed=seed,students=25,first_min=min(counts),first_mean=round(sum(counts)/len(counts),2),first_max=max(counts),optimal=best['affordable']))
Path('order-sensitivity.json').write_text(json.dumps(records,indent=2))
print('PASS: optimiser at least as good as all 300 shuffled first-come comparisons across ten synthetic scenarios')
print(json.dumps(records,indent=2))
