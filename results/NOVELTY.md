# Novelty verdicts

Verdicts: **known** / **probably new** / **new as far as searched**. Every candidate that reached the "serious" stage is listed,
including the ones we dropped. "Opened" = we (or a fetch agent on our behalf) read the paper's abstract or full text.

| # | Candidate | Verdict | Evidence |
|---|---|---|---|
| K1 | Uniform "level 4" rule: f_m ≤ 3; m, m+1 both parts ⇒ both once; m, m+2 both parts ⇒ neither thrice (1 at most once, 2 at most twice) ⇒ parts ≡ 1,3,4,6,8,9,11 (mod 12); smallest part ≥3 ⇒ parts ≡ 3..9 (mod 12) | **known** | Exactly Kanade–Russell "staircase" Identities 7, 7a (arXiv:1803.02515; forbidden patterns i+(i+1)+(i+1), i+i+(i+1), i+(i+2)^3, i^3+(i+2), i^4); proved by L. Wang, arXiv:2609.07822 (abstract opened). Dropped. |
| K2 | Uniform level-3 rules giving mod 12 products {1,3,4,6,7,10,11}, {2,3,5,6,7,8,11} and reflections | **known** | Kanade–Russell I5, I6 (arXiv:1411.5346) and companions I5a/I6a (Russell's thesis, via 1803.02515 / 2609.07822 abstracts). |
| K3 | Period-3 window-3 rules ⇒ mod 9 products {1,3,6,8},{2,3,6,7},{3,4,5,6},{2,3,5,8},{1,4,6,7} | **known** | Kanade–Russell mod 9 (1411.5346) and Hickerson companions (mentioned in Uncu–Zudilin 2106.02959 abstract). |
| K4 | Period-3 distinct-part gap rules ⇒ {2,3,9,10} mod 12 and companion | **known** | Capparelli's identities. |
| T1 | Two-colour rule (A,B distinct; no |a−b|=1 across colours; no |a−a'|=2 in A) ⇒ products GG×(Little Göllnitz), mod 8, refined by number of parts | **trivially equivalent to known** | Proved (results/RESULTS.md R1), not in Dabbagh 2203.15378, Biswas–Saikia 2507.10020, Dousse–Lovejoy 1612.05423 (all opened). BUT swapping colours on odd sizes maps it bijectively to pairs (Göllnitz–Gordon partition, Little Göllnitz partition). Not a contribution. |
| E1 | Distinct parts; m≡0 (3) bars m+1; m≡1 bars m+2, m+3; m≡2 bars m+1,…,m+4 ⟺ distinct parts ≢ 4, 5 (mod 6) (refined by #parts ≡1, ≡2 mod 3) | **known (relabelling of Capparelli)** | The map m ↦ m−1 (m≡2 mod 3), m ↦ m−2 (m≡1 mod 3), m ↦ m (m≡0) sends Capparelli partitions onto E1 partitions **as sets** (checked n ≤ 40, src/shiftmap.py). So E1 = Capparelli/Alladi–Andrews–Gordon refined identity with a→a/q, b→b/q². Dropped. |
| C | (M,a)-family: distinct parts; forbidden pairs (Mk−a,Mk), (Mk, M(k+1)−a), (Mk−a, M(k+1)−a); other residues free ⟺ distinct parts ≢ −a (mod 2M) | **probably known in substance** (dilated Lebesgue identity; for M=2 the Little Göllnitz theorem is the q→q² dilation of Lebesgue, per Alamoudi–Alladi 2502.04712) | Proved here (results/RESULTS.md). Our explicit general-M gap rule was not seen in the papers we opened, but it is a routine combinatorial reading of Lebesgue's identity with q→q^M; we do not claim it as a contribution. |
