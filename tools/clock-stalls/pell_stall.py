def ordm(M,m):
    I=(1,0,0,1)
    def mul(A,B):
        return ((A[0]*B[0]+A[1]*B[2])%m,(A[0]*B[1]+A[1]*B[3])%m,
                (A[2]*B[0]+A[3]*B[2])%m,(A[2]*B[1]+A[3]*B[3])%m)
    C=tuple(x%m for x in M); k=1
    while C!=I: C=mul(C,tuple(x%m for x in M)); k+=1
    return k
def power(M,n,m):
    R=(1,0,0,1); B=tuple(x%m for x in M)
    def mul(A,B):
        return ((A[0]*B[0]+A[1]*B[2])%m,(A[0]*B[1]+A[1]*B[3])%m,
                (A[2]*B[0]+A[3]*B[2])%m,(A[2]*B[1]+A[3]*B[3])%m)
    while n:
        if n&1: R=mul(R,B)
        B=mul(B,B); n>>=1
    return R
P=(2,1,1,0)   # Pell: x' = 2x + y
print("PELL clock P=[[2,1],[1,0]]")
for m in (13,169,13**3):
    print(f"  ord mod {m:5} = {ordm(P,m)}")
print("  stall at 13 ->169 :", ordm(P,13)==ordm(P,169))
print("  P^7 mod 169 =", power(P,7,169), " = 70*I?", power(P,7,169)==(70%169,0,0,70%169))
print("  P^14 mod 169 =", power(P,14,169), "  (70^2 mod 169 =", 70*70%169, ")")
print("  70^2+1 =", 70*70+1, "= 169 *", (70*70+1)//169)
print("  99 = -70 mod 169:", (99+70)%169==0)
print("  F8,L8 =", 21, 47, " L8^2-5F8^2 =", 47*47-5*21*21)
print("\nGOLDEN clock for contrast, G=[[3,-1],[1,0]]")
G=(3,-1,1,0)
for m in (13,169):
    print(f"  ord mod {m:5} = {ordm(G,m)}")
print("  stall at 13?", ordm(G,13)==ordm(G,169))
