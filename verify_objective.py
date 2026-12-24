"""Check the optimiser against exhaustive enumeration on tiny independent cases."""
from itertools import product
from random import Random
from optimise import solve
rng=Random(23)
for case in range(12):
 students=[dict(id=i,size=rng.choice(['S','M']),budget=rng.randrange(231)) for i in range(3)]
 items=[dict(id=i,type=i%3,size=rng.choice(['S','M']),price=rng.randrange(21)) for i in range(5)]
 best=(-1,-1)
 for owners in product(range(-1,3),repeat=len(items)):
  costs=[230]*3; used=set(); valid=True
  for item,owner in zip(items,owners):
   if owner<0: continue
   key=(owner,item['type'])
   if key in used or students[owner]['size']!=item['size']: valid=False;break
   used.add(key);costs[owner]-=[100,80,50][item['type']]-item['price']
  if valid: best=max(best,(sum(c<=s['budget'] for c,s in zip(costs,students)),sum(230-c for c in costs)))
 result=solve(dict(students=students,items=items))
 assert result['optimal'] and (result['affordable'],result['savings'])==best,(case,best,result)
print('PASS: 12 tiny cases match independent exhaustive search on both objectives')
