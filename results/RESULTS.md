# Results (findformula5 run, 2026-12-01)

Labels: **Theorem (proved)** = complete proof written here and checked; **Verified to order N** = numerical only;
**Negative result** = a precisely-stated search whose answer was "nothing", with the search space and evidence.
Every claim below is re-checked by `python3 verify_all.py`.

> Honest headline: no new identity of medium significance was found. The genuinely positive mathematics below is either
> (R1) correct-but-trivial or (R2) probably known in substance. Several "discoveries" during the run turned out to be
> known and were dropped (see NOVELTY.md). The negative results (N1–N8) are new *answers to new questions* and are the
> most useful output.

---------------------------------------------------------------------------------------------------------------------

## R1. A two-colour identity mod 8 — Theorem (proved); significance: trivial

**Statement.** Let a two-coloured partition be a pair (S_A, S_B) of finite sets of positive integers (an integer may lie
in both); weight = ΣS_A + ΣS_B. Require (i) no a∈S_A, b∈S_B with |a−b| = 1; (ii) no a, a'∈S_A with |a−a'| = 2.
With "fictitious" parts at 0 (x = A at 0, y = B at 0):

| start (x,y) | generating function |
|---|---|
| (0,0) | 1/((q;q⁸)²(q⁴,q⁵,q⁶,q⁷;q⁸)) = GG₁·LG₁ |
| (0,1) | 1/((q,q²,q³,q⁴;q⁸)(q⁷;q⁸)²) = GG₁·LG₂ |
| (1,0) | 1/((q,q³,q⁴,q⁶;q⁸)(q⁵;q⁸)²) = LG₁·GG₂ |
| (1,1) | 1/((q²,q⁴,q⁵,q⁷;q⁸)(q³;q⁸)²) = GG₂·LG₂ |

(GG = Göllnitz–Gordon, LG = Little Göllnitz products.) The identities hold refined by the total number of parts.

**Proof 1 (q-difference).** Let g(z)=Σ zⁿ q^{n²}(−q;q²)ₙ/(q²;q²)ₙ, h(z)=Σ zⁿ q^{n²+n}(−q^{−1};q²)ₙ/(q²;q²)ₙ.
Termwise: g(z)=h(zq)+zq·g(zq²) and h(z)=g(zq)+zq·g(zq³). The 2-colour state functions satisfy a 5-equation system
(state = contents at sizes −1,0), whose unique solution with value 1 at z=0 is a=g(z)h(z), b=g(z)g(zq), c=h(z)g(zq²),
d=g(zq)g(zq²) (substitution reduces every equation to the two relations above). Product evaluations of g(1), g(q),
g(q²), h(1) are the classical GG/Little Göllnitz identities.

**Proof 2 (bijection, which is why this is trivial).** Swap the colours of every part of odd size. Condition (i) becomes
"no two parts of the same new colour differ by 1", (ii) becomes "even parts of one colour / odd parts of the other
colour do not differ by 2": the two colour classes become exactly a Göllnitz–Gordon partition and a Little Göllnitz
partition. So R1 is a disguised product of two classical theorems.
Evidence: src/twocol.py, src/zcheck.py (z-refined to q^40), brute force src/brute8.py, verify_all.py (q^200).

## R2. A dilated-Lebesgue family — Theorem (proved); novelty: probably known in substance

**Statement.** Fix M ≥ 2, 1 ≤ a ≤ M−1. Among partitions into distinct parts, forbid the pairs
(Mk−a, Mk), (Mk, M(k+1)−a), (Mk−a, M(k+1)−a) (k ≥ 1); parts ≢ 0, −a (mod M) are unrestricted. Then the number of such
partitions of n equals the number of partitions of n into distinct parts none ≡ −a (mod 2M).

**Proof.** Blocks {X_k=Mk−a, Y_k=Mk}. With A(z) (previous block empty) and B(z) (previous block non-empty), z counting
block-parts and p=q^M: A(z)=A(zp)+z(q^{M−a}+q^M)B(zp), B(z)=A(zp)+zq^M B(zp). Hence the coefficient of zⁿ in A is
aₙ = p^{n(n+1)/2}(−q^{−a};p)ₙ/(p;p)ₙ (checked by direct substitution), and by Lebesgue's identity
Σ (c;p)ₙ p^{n(n+1)/2}/(p;p)ₙ = (−p;p)_∞(cp;p²)_∞ with c=−q^{−a}: A(1)=(−q^M;q^M)_∞(−q^{M−a};q^{2M})_∞. Multiplying by the
free classes gives the claim. Verified numerically for all 2≤M≤8, 1≤a<M to q^300 (src/lebfam.py).
Novelty: a routine combinatorial reading of Lebesgue's identity under q→q^M (M=2 is the Little Göllnitz theorem); not
claimed as a contribution.

---------------------------------------------------------------------------------------------------------------------

## Negative results (new questions, answered "no" within stated spaces)

**N1. Overpartition analogues of distance-2 periodic rules** (sweep4, ~230k rules, period ≤ 3): no rule has an
infinite-product generating function (period ≤ 40, checked to q^120).

**N2. No product refinements of the Kanade–Russell identities.** For the 5 mod-9, 4 mod-12 and 2 staircase (7, 7a)
identities: F(x,q) with x marking parts in any residue subset mod 2..6, singletons/pairs mod 9 and 12, #distinct sizes,
#repeated sizes (2,860 tests) and weighted statistics (weights 0/1/2 per residue mod 3, 6; 8,250 tests) is never a
two-variable infinite product (checked to q^90, x-degree 6). Control: Capparelli's identity *does* show its
Alladi–Andrews–Gordon refinement in the same test. (src/refine*.py)

**N3. No non-trivial signed products** (x = −1 or a cube root of unity) for the same identities: the only hits are
"sign on odd parts", i.e. q→−q. (src/signed_run.py)

**N4. Nandi's level-4 A2(2) identities have no product refinement** by residue-class statistics mod 2..7, 14, or
weighted statistics mod 2..4 (1,359 tests; Nandi's rule incl. the non-local condition N6 reimplemented, src/nandi.py,
reproduces all three mod-14 identities). Contrast: level 3 (Capparelli) does refine.

**N5. The Kanade–Russell mod 9 / mod 12 identities are sporadic in their natural template.** The single template
"at most k parts in any d consecutive sizes; if a block of k consecutive parts lies in d−1 consecutive sizes its sum is
≡ c (mod D)" reproduces all 5 KR mod-9 identities (k=2) and all 4 KR mod-12 identities (k=3), but for k=4,5,6,
d∈{3,4}, D∈{2..6}, all c and initial conditions (4,400 rules) there is no further product. (src/krk*.py)

**N6. No parity analogues of Kanade–Russell** (Andrews-2010-style parity restrictions on the KR template, 1,104 rules):
only trivial products. (src/krparity.py)

**N7. n-colour (Agarwal–Andrews) partitions with parity-dependent weighted-difference thresholds** (23,400 rules):
only the products already known in the Agarwal school (survey thesis, Thapar 2016) and Andrews' SIP Theorem 31; no
product refinement of Agarwal–Andrews Theorems 18/19 or of the mod 16/20 identities (80 tests).

**N8. "Sum of two products" generating functions** in the uniform, distinct-part-gap and pattern spaces: every rule whose
series times (q;q)_∞ (or similar) is theta-sparse is either (polynomial)×(product) or a known identity with shifted
initial conditions (a linear combination of known products). (src/thetascan.py, theta_classify.py)

## Rediscoveries (independent; known, dropped)
Kanade–Russell staircase Identities 7, 7a; KR mod 9 and mod 12 sets; Capparelli in a relabelled form ("E1": distinct parts
≢ 4,5 mod 6 — the Alladi–Andrews–Gordon refinement with a→a/q, b→b/q²; set-level relabelling verified); a level-L
family giving all A2(2) level-(2L+1) principal characters — identical as sets to Meurman–Primc (1999) §11.
