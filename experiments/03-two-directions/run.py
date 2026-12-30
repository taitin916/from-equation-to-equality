import random, itertools, math, time, json, csv, sys
# stdlib only, Python 3.12

def planted_sat(n, rng):
    m = int(4.26*n); key = [rng.random()<0.5 for _ in range(n)]; clauses=[]
    while len(clauses)<m:
        vs = rng.sample(range(n),3); lits=[(v, rng.random()<0.5) for v in vs]
        if any(key[v]==s for v,s in lits): clauses.append(lits)
    return clauses, key

def count_sat(clauses,n):
    S=0; sols=[]
    for mask in range(1<<n):
        ok=True
        for cl in clauses:
            if not any(((mask>>v)&1)==1 if s else ((mask>>v)&1)==0 for v,s in cl):
                ok=False; break
        if ok: S+=1; sols.append(mask)
    return S,sols

def filter_sat(clauses,n):
    # majority polarity guess
    score=[0]*n
    for cl in clauses:
        for v,s in cl: score[v]+= 1 if s else -1
    guess=sum((1<<v) for v in range(n) if score[v]>0)
    return guess

def subset(n,rng):
    w=[rng.randint(1,100) for _ in range(n)]
    key=[rng.random()<0.5 for _ in range(n)]
    if not any(key): key[0]=True
    target=sum(wi for wi,k in zip(w,key) if k)
    return w,target,key

def count_subset(w,target):
    n=len(w); S=0; sols=[]
    for mask in range(1<<n):
        if sum(w[i] for i in range(n) if mask>>i &1)==target:
            S+=1; sols.append(mask)
    return S,sols

def filter_subset(w,target):
    order=sorted(range(len(w)),key=lambda i:-w[i]); rem=target; guess=0
    for i in order:
        if w[i]<=rem: guess|=1<<i; rem-=w[i]
    return guess if rem==0 else None

def run(mode):
    rows=[]
    sizes=[12,16,20] if mode=='cal' else [14,18,22,24]
    reps=5 if mode=='cal' else 10
    base=1000 if mode=='cal' else 2000
    for n in sizes:
        for r in range(reps):
            rng=random.Random(base+n*100+r)
            # SAT both directions: build (plant) + solve (enumerate/filter)
            t0=time.time(); cl,key=planted_sat(n,rng); S,sols=count_sat(cl,n)
            g=filter_sat(cl,n); ok=g in sols; dt=time.time()-t0
            rows.append(dict(type='SAT',n=n,rep=r,states=1<<n,S=S,log2S=round(math.log2(S),3) if S else None,
                             filter_ok=ok,time=round(dt,3)))
            rng=random.Random(base+50000+n*100+r)
            t0=time.time(); w,tgt,key=subset(n,rng); S,sols=count_subset(w,tgt)
            g=filter_subset(w,tgt); ok=(g in sols) if g is not None else False; dt=time.time()-t0
            rows.append(dict(type='SUBSET',n=n,rep=r,states=1<<n,S=S,log2S=round(math.log2(S),3) if S else None,
                             filter_ok=ok,time=round(dt,3)))
    return rows

if __name__=='__main__':
    mode=sys.argv[1]
    rows=run(mode)
    json.dump(rows,open(f'./{mode}-results.json','w'),indent=1)
    for t in ['SAT','SUBSET']:
        for n in sorted(set(r['n'] for r in rows)):
            sub=[r for r in rows if r['type']==t and r['n']==n]
            print(t,n,'meanS',round(sum(r['S'] for r in sub)/len(sub),2),
                  'meanlog2S',round(sum(r['log2S'] or 0 for r in sub)/len(sub),2),
                  'filter_ok',sum(r['filter_ok'] for r in sub),'/',len(sub),
                  'n^2',n*n)
