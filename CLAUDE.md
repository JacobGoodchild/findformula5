# findformula5: discovering new Rogers–Ramanujan-type identities

You're working in the GitHub repo **JacobGoodchild/findformula5** (new and empty). Work directly on **`main`**, and commit and push often.

This is a long, autonomous research run. I won't be watching, so don't ask me questions. Make the most reasonable call, write down why in the log, and keep going. Don't stop early because "enough has been done". Keep exploring, proving and checking for as long as you can. If your environment lets you schedule wake-ups or reminders to yourself, keep one set at all times, so that hitting a usage limit pauses the run instead of ending it.

**First thing:** copy this whole brief into `CLAUDE.md` at the top of the repo, with an empty `## Progress log` section underneath. That file is your memory if you get restarted. Read it again whenever you resume.

---

## The goal

Discover and **prove** genuinely **new** partition identities of Rogers–Ramanujan type. In other words, find two different ways of counting partitions (or a $q$-series sum and an infinite product) that are always equal, where nobody has written that equality down before.

I want **real, medium-level contributions**: results that people working on partitions and $q$-series would notice and cite. Ideally that means a whole **family** of identities, a new general theorem, or a new mechanism that produces many identities, rather than one isolated equation.

Two outcomes count as failure: finding nothing, and finding things nobody cares about. Steer away from both.

## What I do NOT want (lessons from my earlier runs)

- **No hunting obscure closed forms** for constants or integrals.
- **No chasing recent papers.** Don't scan recent preprints and answer their small questions or conjectures, and don't spend the run proving other people's open conjectures. Use the literature to know what's already known, not to choose your problem. My last run did this and it produced tiny answers to obscure papers.
- **No moonshots.** Don't try to settle famous long-standing open problems.
- **No rediscoveries.** My earlier runs kept "finding" results that were already published. Check novelty **before** you invest in a direction, and again before you claim anything.
- **No emails, posts, uploads or submissions** of any kind. I publish myself.

## Phase 1: map what's already known (do this BEFORE searching)

Search the web properly and build `known/`, a machine-readable list of known identities and the search spaces that have already been swept. Starting points (use your judgement, and add more):

- Slater's list of 130 identities, plus Sills' corrected and annotated version
- Classical families: Euler, Schur, Göllnitz–Gordon, Andrews–Gordon, Andrews–Bressoud, Capparelli, Rogers–Ramanujan–Gordon, Bressoud's identities
- Computer-search papers: Andrews' "Partitions with short sequences"-style work, Bowman–McLaughlin–Sills, McLaughlin's "Rogers–Ramanujan Computer Searches", Kanade–Russell (IdentityFinder), Kanade–Nandi–Russell, and later follow-ups
- Overpartition, coloured-partition and Lie-algebra-derived identities (Primc, Meurman–Primc, Capparelli-type, Nandi, and so on)
- The OEIS, which is great for checking whether a counting sequence is already known

Then write `known/SWEPT.md`: which kinds of partition rules have already been searched, and how far. Pick search spaces that are **genuinely unexplored**, and log why you think so.

## Phase 2: discovery

You design the method. Some starting points:

- **Rule-side searches.** Define families of partition rules (difference conditions at distance $k$, multiplicity and frequency conditions, parity or colour restrictions, conditions on the smallest or largest part, forbidden sub-patterns, multi-coloured parts, overpartitions and so on). Count the partitions of each $n$ up to a large $N$, then test whether the generating function equals a nice infinite product (congruence conditions, eta-quotients, theta-type products).
- **Sum-side searches.** Search over $q$-hypergeometric sums and look for product forms. Bailey pairs and Bailey chains are a natural engine.
- **Family-first thinking.** When one identity turns up, immediately ask whether it's one member of an infinite family (a modulus $k$, a parameter $a$, more colours) and search for the rest.
- **Try new approaches.** Feel free to invent your own search strategies, and record what worked and what didn't.

Test every candidate to a **high order** (thousands of terms if feasible) before taking it seriously. Kill weak or messy candidates quickly. Spend your time where the results look most surprising and most general.

## Phase 3: novelty check (for every serious candidate)

Before investing in a proof, check:
1. against your `known/` database,
2. the OEIS, for both sides' sequences,
3. a proper web and literature search (arXiv, Google Scholar-type searches, the key papers above).

Record the verdict in `results/NOVELTY.md`: **known**, **probably new**, or **new as far as searched**, with the searches you did. Drop anything that's known.

## Phase 4: proofs

Try hard to **prove** the best candidates, using whatever works: Bailey pairs and chains, $q$-difference equations, Andrews' linked-equations and recurrence methods, constant-term methods, bijections, or $q$-WZ / $q$-Zeilberger certification where possible. Computer-checkable certificates are ideal.

Label every result honestly:
- **Theorem (proved)**: a complete proof is written out and checked.
- **Verified to order $N$**: matches to high order, but has no proof.
- **Conjecture**: partially verified.

## Phase 5: independent check

Spawn **a fresh agent that hasn't seen your work** to act as a referee. It should check every proof, rerun the numerical checks, redo the novelty searches independently, and judge whether each result is trivial, known, or interesting. Fix what it finds, or downgrade.

Keep a `verify_all.py` (or similar) that re-checks every claimed identity numerically from scratch.

## Output

- `results/RESULTS.md`: every result with its exact statement, label, proof (or proof file), numerical evidence and novelty verdict.
- `SUMMARY.md`, for me, in **plain English, no jargon**:
  - the best result, explained simply in two or three lines;
  - an honest answer to: **"Would people working on partitions cite this? Why or why not?"**;
  - what didn't work;
  - the most promising unfinished idea, and what it would take to finish it.
- A README with a short note that the work was done by an AI system (Claude) directed by me.

**Don't write a paper yet.** I'll ask for the write-up separately when I'm ready. I'll then publish it myself as a Zenodo preprint.

## Ground rules

1. **Verify everything.** If a check fails, the result is wrong until shown otherwise.
2. **Never invent citations, numbers, quotes or authors.** Only cite what you actually opened.
3. **Honest labels.** Never call something proved when it was only matched numerically, or new when you haven't searched.
4. **Compute on this session's own machine only.** No GitHub Actions or other cloud services, and don't hammer websites with automated requests.
5. Run long jobs in the background with logs and resumable progress, and don't leave stray processes running.

Go: write `CLAUDE.md`, set up any wake-ups, then start Phase 1.

---

## Run parameters
- Run started 2026-12-01 11:49 UTC. User asked: run for 5 hours (until ~16:49 UTC) or until told to stop. Do NOT stop before then.
- Work on `main` (as the brief says). Commit + push often.

## Progress log

- Setup. Wake-up scheduled (send_later). Env: python3 + numpy/sympy/mpmath (pip installed), 4 cores.
- Phase 1 lit search started (Kanade–Russell 1411.5346 and KNR 1902.00790 search spaces read via fetch agent;
  KR screened to q^30, KNR to q^25; no enumerated ranges). Built src/engine.py (frequency-window rule GFs + product
  detection by exponent periodicity) — reproduces RR, Andrews–Gordon, Göllnitz–Gordon.
- Sweep1 (period P<=2, window<=3, single linear constraint per residue): only known identities (AG, parity-AG of
  Andrews/Kursungoz type mod 8,12,20, dilations). Decision: move to richer space.
- engine2.py: multiple constraints per residue incl. 'indicator' constraints (parts i,j not both present).
  Reproduces Kanade–Russell mod 9 I1. Sweep2 = distance-2 condition (f_i+f_{i+1}+f_{i+2}<=K3) + per-residue-mod-P caps
  and adjacency bans; strictly contains KR "congruence at distance 1" templates. Running in background (logs/sweep2.log).
- sweep2 (P<=5, K3=2; P<=4 K3=3, indicator bans) -> only RR, GG, Little Gollnitz, KR mod 9 (I1-I4 + 1,4,6,7 Hickerson),
  plus trivial decomposable products. engine2 got 'ge' pattern bans; reproduces KR mod 12 I5.
- sweep3 (pattern bans, P<=3): only KR mod 9, KR mod 12 (+2 reflected companions {1,2,5,6,8,9,11},{1,4,5,6,7,9,10}).
- sweep4 overpartition analogues of distance-2 periodic rules (engine3.py, transition caching): ZERO product hits
  (P<=3). Negative result: naive overpartition KR-analogues don't give products.
- sweep5: uniform (P=1) rules: window-W sum <=K, cap c, upward-closed bans on (f_m,f_{m+1}) and (f_m,f_{m+2}).
  W=2 gives AG + Bressoud (mod 10 etc). W=3,K=4 gives NEW-LOOKING mod 12 hits: c=3, U1={(1,2),(2,1)},
  U2={(1,3),(3,1)}: product excl {0,+-2,+-5} (init (0,1)) and excl {0,+-1,+-2} (init (0,3)). TO CHECK novelty.
- The two level-4 mod-12 hits = Kanade–Russell staircase Identities 7 / 7a (arXiv:1803.02515), SAME forbidden
  patterns (i+(i+1)+(i+1), i+i+(i+1), i+(i+2)^3, i^3+(i+2), i^4; init 1+1, 2+2+2 forbidden). Proved by L. Wang
  arXiv:2609.07822 (abstract read). => KNOWN, dropped. Engine now independently re-finds KR mod 9 (I1-I4 + Hickerson),
  KR mod 12 (I5, I6, I5a, I6a-type companions, 7, 7a). Strong evidence these spaces are exhausted.
- Next: (a) 2-colour uniform rules (sweep7), (b) residue-dependent-level Gordon rules P=3,4 (sweep8).
- sweep7 (2-colour uniform): coupled rule "A,B distinct; no a in A, b in B with |a-b|=1; no a,a' in A with
  |a-a'|=2" gives products GG x LittleGollnitz mod 8 (4 inits), verified brute force + z-refined to q^40, PROVED via
  q-difference system. BUT then found a trivial bijection: swap colours on odd sizes -> (GG partition, LG partition).
  Same trick explains coupled mod-5 (RR x RR) ones. => proved but TRIVIAL (disguised product). Recorded as negative.
- Lit check of 2203.15378 (Dabbagh), 2507.10020, 1612.05423: none contain it (moot given triviality).
- Launch sweep6: uniform W=4 (distance <=3 bans), aiming at large moduli (our edge: screening to q^120 vs KR q^30).
- NOTE: earlier entries had guessed clock times that were wrong; removed. Real clock: run start 11:49 UTC, at this note 12:15 UTC. Always use `date -u`.
- (12:10-12:25 UTC) sweep8 = distinct parts + residue-dependent forbidden differences (Capparelli's rule space).
  Reproduces Schur, Capparelli 1&2, GG, Little Gollnitz. NEW-LOOKING:
  * C-family (M,a): forbidden pairs (Mk-a,Mk),(Mk,M(k+1)-a),(Mk-a,M(k+1)-a), others free <-> distinct parts
    not == -a mod 2M. PROVED (2-state q-difference system -> Lebesgue identity with q->q^M, a->-q^{-a}).
    Verified M<=8 all a to q^300. Probably a reformulation of dilated Lebesgue (Alladi hierarchy) - novelty TBD.
  * E1: distinct; m==0(3) bars m+1; m==1 bars m+2,m+3; m==2 bars m+1..m+4  <->  distinct parts not == 4,5 (mod 6).
    Exact to q^800 + brute. Refined (x: #parts==1 mod3, y: #==2 mod3) matches (-xq;q^6)(-yq^2;q^6)(-q^3;q^3) to q^60
    => looks like a weight-shift of the Alladi-Andrews-Gordon refined Capparelli identity. Testing shift map
    phi (m==2 mod 3 -> m-1, m==1 -> m-2) Capparelli -> E1.
  * Alamoudi–Alladi 2502.04712 read (agent): describes an infinite hierarchy (Euler, Lebesgue, Capparelli) with dilation;
    does not list C1/E1; companion paper [2] in preparation.
- 12:35 UTC USER INTERVENTION: user angry — stop rediscovering/census work; must search an area NO-ONE has searched,
  check novelty FIRST, then search. All census jobs killed. Census idea dropped.
- Novelty-first checks: (a) non-local/automaton gap-pattern rules -> already being searched (arXiv:2611.04020 "Automatic
  partition identities", Nov 2026) -> DROP. (b) Product-type REFINEMENTS (2-variable products, like Alladi–Andrews–Gordon
  for Capparelli) of KR mod 9 / KR mod 12 / staircase identities: searches found none (Uncu–Zudilin 2106.02959 have
  finite sum refinements only). -> PURSUE: compute F(x,q), x marking #parts in residue sets mod m, test bivariate
  product form via bivariate exponent extraction. Control: Capparelli must show AAG refinement.
- 12:50 UTC Refinement test DONE (src/refine*.py, signed_run.py). Control: Capparelli refined by #parts≡1 or ≡2 mod 3
  detected as bivariate product (AAG) — engine OK. RESULT: for 11 KR-family identities (mod 9 x5, mod 12 x4, staircase
  7/7a): NO bivariate product refinement for x marking parts in any residue subset mod 2..6, singletons/pairs mod 9,12,
  #distinct sizes, #repeated sizes (2860 tests), nor weighted (0/1/2 per residue mod 3, 6; 8250 tests); NO non-trivial
  signed products (x=-1, cube roots of unity; only sign on odd parts = q->-q, trivial). Negative "rigidity" result.
- 13:00 UTC Novelty-first: n-copies-of-n (Agarwal–Andrews) — no computer search found in literature. Built src/ncolour.py
  (DP over key n+j, O(N^3)); brute-force validated (30 rules); reproduces AA Thm 18 (wd>0 -> not 0,±4 mod 10) and
  Thm 19 (wd>=0 -> not 0,±6 mod 14). Basic sweep (subscript rule by part parity x wd>=c x smallest-part) gave
  mod 16 (±2..±5) [same product as Andrews SIP Thm 31 'even subscripts'], mod 20 (odd ∪ ±4), mod 20 (±2..±7),
  odd-parts — all probably in Agarwal 1988 JNT / Thapar thesis => likely KNOWN. Agent extracting known list.
- 13:05 Extension (not seen in literature so far): wd threshold depending on parities of both consecutive parts
  (src/ncolour2.py, ncol_sweep2.py, 23400 rules, N=140).
- 12:50-13:05 UTC n-colour results: parity-dependent wd thresholds give no new products (only RR, GG, LG, Agarwal mod
  16/20 [found in Thapar survey thesis Thms 2.4.5-2.4.6 -> KNOWN], Andrews SIP Thm 31, dilations). No bivariate product
  refinements of AA Thm18/19, Andrews mod 16, Agarwal mod 20 (80 tests). NEGATIVE.
- KR template T(k,d,D,c): one template gives ALL 5 KR mod 9 (k=2) and all 4 KR mod 12 (k=3) identities, but k=4,5,6,
  d=4, D in 2..6 give NOTHING (4400 rules). KR identities are 'sporadic' in this template. NEGATIVE (+ unifying remark).
- Nandi (level 4 A2(2)): implemented incl. non-local N6 (src/nandi.py), reproduces N1,N2,N3 mod 14 exactly. Testing
  whether Nandi has an AAG-type product refinement like Capparelli (novelty check: none found; Dousse-Hardiman-Konan
  give quadruple sums). Running nandi_refine.py.
- 13:10 UTC theta-sum detector (S*(q)_inf sparse but S not single product; src/thetascan.py, theta_classify.py): all
  12 candidates = (poly x product) or rules with NON-STANDARD INITIAL CONDITIONS = linear combos of known products via
  q-difference eqns (e.g. RR with parts>=3 = (G-H)/q). NEGATIVE.
- Parity analogues of KR (period 6: KR template x frequency restrictions by part parity; 1104 rules, novelty search found
  none in literature): only trivial products (conditions become vacuous). NEGATIVE.
- A2(2) observation: Capparelli (lvl 3) and Nandi N1-N3 (lvl 4) products = prod 1/(1-q^n), n != 0, k+3, ±(k0+1),
  ±(k1+1), ±(k0+k1+2) mod 2k+6. Predicts level-5 targets ±2..5, ±1,3,5,7, ±1,4,6,7 mod 16 = confirmed by arXiv:2511.12284
  (Lund, 2025), which attempts level-5 difference conditions via vertex operators: INCOMPLETE (34 leading terms).
  -> target-driven search src/lvl5.py (parity-periodic window-4 rules, 166k) running.
- 13:25 UTC ** CANDIDATE RESULT **: Using the 11 local conditions of Thm 7.1 of arXiv:2511.12284 (basis of (2,1)-specialised
  A1(1) level-2 vacuum module; dual via Borcea to A2(2) level-5 L(5Λ0)), ONLY changing the initial condition:
   no part 1 -> ±2..±5 mod 16 (their theorem);  NO PART 2 -> ±1,±4,±6,±7 mod 16 (= level-5 L(Λ0+2Λ1) product);
   1 AND 2 AT MOST ONCE -> odd parts (= ±1,3,5,7 mod 16 = L(3Λ0+Λ1)).  The paper says it gives NO partition conditions
   for those two modules. Verified exact to q^600 (src/a11dp.py) + literal sub-multiset brute force to q^34
   (src/a11verify.py). Sweep of 2187 starting conditions (a11sweep.py) gives exactly these three products.
   NEXT: novelty check (Meurman–Primc bases for all A1(1) modules; Borcea duality paper; Lepowsky–Milne), then proof.
- 13:40 UTC Level-L family R_L (generalising 2511.12284 Thm 7.1): with caps on small parts gives products of ALL
  A2(2) level-(2L+1) modules for L=1..5 (Capparelli at L=1). BUT Meurman–Primc, Mem. AMS 137 (1999) = math/9806105
  §11 (READ myself, eqs 11.1.12, 11.2.6, 11.2.8) give exactly these partition ideals & products for all levels; my
  R_L sets are IDENTICAL as sets to MP's (2,1)/(1,2) ideals (src/mpcompare.py, all n<=22, L=1,2,3). => KNOWN. Dropped.
  Lesson: MP-type linear 'skip' triple constraints (f_{3j+2}+f_{3j}+f_{3j-1}<=k) were NOT in my earlier sweep spaces.
- Next idea: such MP-type linear triple constraints with other periods / sums might give a LOCAL rule for A2(2) EVEN
  levels (Nandi level 4 needs a non-local condition; level 6 open). Check novelty of any hit.
- 13:55 UTC User stopped the run. All jobs killed. Level-6 A2(2) growth-guided search (src/lvl6*.py) left unfinished.
