import random, math, time, json
import numpy as np
# Python 3.12, numpy 1.26.4. Exact counts: SAT by chunked enumeration,
# subset-sum by DP over sums (exact S). Filter validity checked directly.

def planted_sat(n,rng):
    m=int(4.26*n); key=[rng.random()<0.5 for _ in range(n)]; cl=[]
    while len(cl)<m:
        vs=rng.sample(range(n),3); lits=[(v,rng.random()<0.5) for v in vs]
        if any(key[v]==s for v,s in lits): cl.append(lits)
    return cl,key

def count_sat(cl,n):
    total=0; chunk=1<<20
    for start in range(0,1<<n,chunk):
        masks=np.arange(start,min(start+chunk,1<<n),dtype=np.int64)
        ok=np.ones(len(masks),bool)
        for c in cl:
            sat=np.zeros(len(masks),bool)
            for v,s in c:
                bit=((masks>>v)&1)==1
                sat|= bit if s else ~bit
            ok&=sat
            if not ok.any(): break
        total+=int(ok.sum())
    return total

def sat_ok(cl,guess,n):
    return all(any((((guess>>v)&1)==1)==s for v,s in c) for c in cl)

def filter_sat(cl,n):
    score=[0]*n
    for c in cl:
        for v,s in c: score[v]+=1 if s else -1
    return sum(1<<v for v in range(n) if score[v]>0)

def subset(n,rng):
    w=[rng.randint(1,100) for _ in range(n)]
    key=[rng.random()<0.5 for _ in range(n)]
    if not any(key): key[0]=True
    return w,sum(wi for wi,k in zip(w,key) if k),key

def count_subset(w,target):
    dp={0:1}
    for wi in w:
        nd=dict(dp)
        for s,c in dp.items(): nd[s+wi]=nd.get(s+wi,0)+c
        dp=nd
    return dp.get(target,0)

def filter_subset(w,target):
    order=sorted(range(len(w)),key=lambda i:-w[i]); rem=target; g=0
    for i in order:
        if w[i]<=rem: g|=1<<i; rem-=w[i]
    return g if rem==0 else None

rows=[]
for n in [14,18,22,24]:
    for r in range(10):
        rng=random.Random(2000+n*100+r); t0=time.time()
        cl,key=planted_sat(n,rng); S=count_sat(cl,n); g=filter_sat(cl,n)
        rows.append(dict(type='SAT',n=n,rep=r,states=1<<n,S=S,
            log2S=round(math.log2(S),3) if S else None,filter_ok=sat_ok(cl,g,n),
            time=round(time.time()-t0,2)))
        rng=random.Random(2000+50000+n*100+r); t0=time.time()
        w,tgt,key=subset(n,rng); S=count_subset(w,tgt); g=filter_subset(w,tgt)
        ok=g is not None and sum(w[i] for i in range(n) if g>>i&1)==tgt
        rows.append(dict(type='SUBSET',n=n,rep=r,states=1<<n,S=S,
            log2S=round(math.log2(S),3) if S else None,filter_ok=bool(ok),
            time=round(time.time()-t0,2)))
        print(n,r,rows[-2]['S'],rows[-1]['S'],flush=True)
json.dump(rows,open('./main-results.json','w'),indent=1)
for t in ['SAT','SUBSET']:
    for n in [14,18,22,24]:
        sub=[r for r in rows if r['type']==t and r['n']==n]
        print(t,n,'meanS',round(sum(r['S'] for r in sub)/10,1),
              'meanlog2S',round(sum(r['log2S'] or 0 for r in sub)/10,2),
              'filter_ok',sum(r['filter_ok'] for r in sub),'/10','n^2',n*n)
