# Clock stalls

Four dependency-free scripts. No GPU, no network, seconds to run. Each prints
its own checks, so you can disagree with the conclusions and still reproduce
the numbers.

```
python3 -I clock_orders.py     # element clock-order table, and how rare the halved ratio is
python3 -I pell_stall.py       # the Pell stall at 13, with the supporting identities
python3 -I predict_lifting.py  # predicts 1000 unseen moduli from a rule fitted below 1000
python3 -I stall_sweep.py      # every clock against every prime below 60,000
```

`predict_lifting.py` needs `sympy`; the others need nothing.

## What a stall is

Take a clock: a linear rule `x' = a*x + b*y` on pairs, which is the matrix
`M = [[a,b],[1,0]]`. Run it modulo *p* and it returns to the identity after some
period `pi(p)`. Run it modulo *p²* and the period normally becomes `p * pi(p)`.

Normally. Sometimes the period does not lift at all:

```
M^pi(p) = I  (mod p^2)
```

Call that a stall. It is rare, and each clock has its own set.

## The sweep

Every clock below, every prime below 60,000. Degenerate clocks (discriminant 0,
or finite order) excluded.

| Clock | disc | Stalled primes |
|---|---:|---|
| Fibonacci `x'=x+y` | 5 | none |
| Golden `x'=3x−y` | 5 | 2 |
| Pell `x'=2x+y` | 8 | 13, 31 |
| `x'=6x−y` | 32 | 13, 31 |
| `x'=3x+y` | 13 | 241 |
| `x'=4x−y` | 12 | 103 |
| `x'=4x+y` | 20 | 2, 3 |
| `x'=5x+y` | 29 | 3, 11 |
| `x'=7x−y` | 45 | 2 |
| **`x'=x+2y`** | **9** | **1093, 3511** |
| `x'=5x−y` | 21 | none |
| `x'=x+3y` | 13 | none |

## The row that matters, and why it is not a discovery

`x' = x + 2y` stalls at **1093 and 3511**: the two known **Wieferich primes**,
and the only ones below 10^17. Nothing new was found. That clock factors as
`(x−2)(x+1)`, so its stall condition reduces exactly to `2^(p−1) = 1 (mod p^2)`,
which is the definition of a Wieferich prime.

That is the point of publishing it. The sweep walks into a famous, heavily
studied set from a different direction, which is the evidence that the framing
is picking out something real rather than an artefact. Fibonacci's empty column
says the same thing from the other side: a stall there would be a
Wall–Sun–Sun prime, and none is known.

Two structural observations:

- **The quadratic field matters.** Pell (disc 8) and `x'=6x−y` (disc 32) both lie in Q(√2) and share exactly {13, 31}.
- **The field is not sufficient.** Fibonacci and the golden clock are both disc 5, and one stalls at 2 while the other stalls nowhere below 60,000. The multiplier matters too.

## The Pell stall, in detail

`P = [[2,1],[1,0]]`. Period 28 modulo 13 **and** modulo 169; 364 modulo 2197,
so the stall is exactly one level deep. Supporting identities, all exact:

- `P^7 = 70*I (mod 169)` — after seven ticks every state is multiplied by 70.
- `P^14 = -I (mod 169)` — two passes negate, four return.
- `70^2 + 1 = 4901 = 169 × 29`, so 70 is a square root of −1 mod 169: a genuine quarter turn.
- `99 = -70 (mod 169)`, the opposite quarter turn.

## Prediction, not fitting

`predict_lifting.py` states a rule from the data below 1000 — per prime power
`ord(p^2e) = p^e · ord(p^e)` except the 2¹ stall, composed with CRT — and then
predicts the lifting ratio for every modulus from 1001 to 2000 **without
computing the clock for any of them**. 1000 of 1000 correct.

Honest limit: the lifting law and CRT composition are standard. The load-bearing
empirical claim is that exactly one stalled prime appears in that range. A second
one would change the result, which is precisely what the sweep above goes looking
for in other clocks.

## Why bother

A century of faster machines has added no third Wieferich prime. 1093 was found
in 1909, 3511 in 1922. A Fibonacci stall has been searched for past 10^17 with
nothing found and non-existence unproven.

Those problems are not hard because the hardware is slow.

## Related, and separate

Primitive's grouped-matrix kernel was compared against grouped cuBLAS on the
same 36 exact-match panels across four devices. Archived runs, reported with the
losses in:

| Device | Wins | Median |
|---|---:|---:|
| RTX 5060 | 33/36 | 1.307× |
| RTX PRO 6000 | 35/36 | 1.308× |
| A100 | 35/36 | 1.155× |
| **H100** | **17/36** | **0.986×** |

The H100 loses on both count and median. Any routing rule should name the tested
workload and the exact device, not a GPU family, and default to the reference
implementation for untested shapes. That work is unrelated to the number theory
above and is included only because the same honesty rule applies to both.

Apache 2.0, same as the rest of this repository.
