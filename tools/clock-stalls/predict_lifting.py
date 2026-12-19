"""Does the rule predict the mechanism for an UNSEEN modulus, before the clock runs?

Rule, stated from the 2..1000 data only:
  (A) for every prime power p^e, ord(p^(2e)) = p^e * ord(p^e)
      EXCEPT 2^1, where ord(2) = ord(4) = 3, a stall, factor 1.
  (B) compose with CRT: ord(m) = lcm of the parts.
Prediction for m is then made WITHOUT computing ord(m) or ord(m^2).
"""
from math import gcd
from sympy import factorint

def matord(m):
    if m==1: return 1
    I=(1,0,0,1); M=(3%m,(-1)%m,1%m,0)
    def mul(A,B):
        return ((A[0]*B[0]+A[1]*B[2])%m,(A[0]*B[1]+A[1]*B[3])%m,
                (A[2]*B[0]+A[3]*B[2])%m,(A[2]*B[1]+A[3]*B[3])%m)
    C=M;k=1
    while C!=I: C=mul(C,M);k+=1
    return k
def lcm(a,b): return a*b//gcd(a,b)

base={}
def ordpe(p,e):
    if (p,e) not in base: base[(p,e)]=matord(p**e)
    return base[(p,e)]

def predict(m):
    """Returns (ratio, mechanism) using only base orders and the rule."""
    f=factorint(m); o1=o2=1; stall=False
    for p,e in f.items():
        a=ordpe(p,e)
        b = a if (p==2 and e==1) else a*(p**e)      # rule (A)
        if p==2 and e==1: stall=True
        o1=lcm(o1,a); o2=lcm(o2,b)
    r=o2//o1
    if r==m: mech='full'
    elif r*2==m: mech='half/stall' if stall else 'half/lcm'
    else: mech='other'
    return r,mech

def truth(m):
    a,b=matord(m),matord(m*m)
    r=b//a if b%a==0 else None
    if r==m: return r,'full'
    if r and r*2==m: return r,('half/stall' if m%4==2 else 'half/lcm')
    return r,'other'

LO,HI=1001,2000
bad=[]; n=0
from collections import Counter
c=Counter()
for m in range(LO,HI+1):
    pr,pm=predict(m); tr,tm=truth(m); n+=1
    c[pm]+=1
    if (pr,pm)!=(tr,tm): bad.append((m,pr,pm,tr,tm))
print(f"UNSEEN range {LO}..{HI}, {n} moduli. Rule fitted on 2..1000 only.")
print(f"ratio AND mechanism predicted correctly: {n-len(bad)}/{n}")
print("mismatches:", bad[:8] if bad else "none")
print("\npredicted mechanism mix:", dict(c))
