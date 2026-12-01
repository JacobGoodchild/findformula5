# What has been swept (by others and by us)

All "frequency" language: f_i = number of times part i appears.

## By other people (from papers we actually read or saw)
| Search | Space | Depth | Source |
|---|---|---|---|
| Kanade–Russell IdentityFinder (2014) | smallest-part/multiplicity, difference-at-distance λ_j−λ_{j+k}≥d, "congruence at distance" (if λ_j ≤ λ_{j+A}+B then λ_j+…+λ_{j+A} ≡ C mod D) | screened to q^30, verified to q^500; parameter ranges not enumerated | arXiv:1411.5346 (read via fetch agent) |
| Kanade–Nandi–Russell (2019) | forbidding "A-th flattest length-B sub-partitions of n′ ≡ C mod D" + fictitious zeros | screened to q^25 | arXiv:1902.00790 (read) |
| McLaughlin–Sills–Zimmer (2009); Bowman–McLaughlin–Sills | sum-side (q-hypergeometric, Bailey pair) searches | – | arXiv:1812.08222, math/0607202 (seen) |
| Andrews parity & follow-ups (Kurşungöz, Kim–Yee, Dousse–Jang(–Jouhet)) | AG / Bressoud frequency conditions + parity restrictions on odd/even parts | theory | 2603.05300, 2507.13239 (seen) |
| Linked partition ideals (Andrews; Chern; Chern–Li; Takigiku–Tsuchioka automata) | general framework for frequency-window rules; proofs via q-difference systems | theory + proofs | 1907.06363, 1809.08655, 1910.12461 (seen) |
| Coloured/Lie-theoretic (Primc, Meurman–Primc, Capparelli, Nandi, Dousse–Konan, Russell 3-coloured mod 10) | coloured difference conditions from crystals/vertex operators | – | 1911.13191, 2306.16251, 2509.07169 (seen) |
| Cylindric partitions (Corteel–Welsh, Corteel–Dousse–Uncu, Warnaar, Tsuchioka) | A2 RR identities | – | 2011.12828, 2205.04811 (seen) |

## By us (this run). Screening order N=120–160, products = periodic exponent sequences (any eta-quotient)
| Sweep | Space | Size | Outcome |
|---|---|---|---|
| sweep1 | period P≤2 in part size, window ≤3, one linear constraint Σc_j f_{i+j}≤K per residue, allowed-frequency sets | ~110k rules | only RR, AG, Andrews-parity-type (mod 8/12/20), dilations |
| sweep2 | f_i+f_{i+1}+f_{i+2} ≤ K3 (K3=2: P≤5; K3=3: P≤4) + per-residue caps + "not both present" bans | ~300k | only RR, GG, Little Göllnitz, KR mod 9 (I1–I4, 1,4,6,7) |
| sweep3 | as sweep2 + upward-closed pattern bans on (f_i,f_{i+1}) per residue, P≤3 (K3=3), P≤3 (K3=2) | ~350k | KR mod 9, KR mod 12 I5/I6 + reflected companions |
| sweep4 | overpartition analogues of sweep2/3 rules, P≤3 | ~230k | **no products at all** |
| sweep5 | uniform rules: window-W sum ≤ K, cap c≤4, all upward-closed bans on (f_m,f_{m+1}),(f_m,f_{m+2}); W=2 (K≤4), W=3 (K≤5) | ~180k | AG, Bressoud, KR mod 12, and two mod-12 hits at level 4 (under novelty check) |

## Judgement: what looks genuinely unexplored
- Window-2 and window-3 rules with small periods are thoroughly mined: our much larger sweeps (to order ≥120 instead of 25–30)
  recovered exactly the known identities. This is itself evidence that the KR/KNR lists are close to complete in these spaces.
- Higher "level" (more parts allowed per window, K≥4) uniform rules were not swept by KR/KNR (their templates are
  congruence-at-distance with small D). This is where our only unknown-looking hits are.
