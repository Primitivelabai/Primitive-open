"""Stall sweep: for each clock x' = a*x + b*y and each prime p, does the period lift?

Stall  <=>  M^pi(p) = I (mod p^2).  Then the lifting factor is 1, not p.
Period pi(p) is found as the least divisor of a known multiple that gives I.
"""
from sympy import factorint, primerange, legendre_symbol

def mk(a,b): return (a,b,1,0)
def mul(A,B,m):
    return ((A[0]*B[0]+A[1]*B[2])%m,(A[0]*B[1]+A[1]*B[3])%m,
            (A[2]*B[0]+A[3]*B[2])%m,(A[2]*B[1]+A[3]*B[3])%m)
def mpow(M,n,m):
    R=(1,0,0,1); B=tuple(x%m for x in M)
    while n:
        if n&1: R=mul(R,B,m)
        B=mul(B,B,m); n>>=1
    return R
I=(1,0,0,1)

def period(M,p):
    N=p*(p*p-1)                       # safe multiple of the order
    for q,e in factorint(N).items():
        for _ in range(e):
            if N%q==0 and mpow(M,N//q,p)==I: N//=q
            else: break
    return N

def stalls(M,limit):
    out=[]
    det=M[0]*M[3]-M[1]*M[2]
    for p in primerange(2,limit):
        if det%p==0: continue
        k=period(M,p)
        if mpow(M,k,p*p)==I: out.append(p)
    return out

CLOCKS=[("Fibonacci  x'=x+y",      mk(1,1)),
        ("Golden     x'=3x-y",     mk(3,-1)),
        ("Pell       x'=2x+y",     mk(2,1)),
        ("Half-Pell  x'=2x-y+",    mk(2,-1)),
        ("Tribon-ish x'=3x+y",     mk(3,1)),
        ("Lucas-4    x'=4x-y",     mk(4,-1)),
        ("x'=x-y (6-cycle)",       mk(1,-1)),
        ("x'=5x-y",                mk(5,-1))]
LIM=100000
print(f"stalled primes p < {LIM}:  M^pi(p) = I mod p^2\n")
for name,M in CLOCKS:
    s=stalls(M,LIM)
    print(f"  {name:22} disc={M[0]**2+4*M[1]:5}  {s if s else 'none'}")
