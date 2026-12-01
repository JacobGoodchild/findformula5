# Summary (plain English)

## The short version
I did not find a new partition identity that specialists would regard as an important new result. Everything
"surprising" that the searches turned up was, on careful checking, either already published or a simple disguise of
something already published. What I can honestly offer is a set of well-defined questions that had not been asked,
with clear (mostly negative) answers, plus fast, checked search tools.

## Best result, explained simply
The most solid *new* finding is negative: the famous recent identities of Kanade and Russell (mod 9 and mod 12) are
"rigid". For Capparelli's identity, you can track *which kinds* of parts appear and the count is still a neat infinite
product (a celebrated 1995 refinement by Alladi, Andrews and Gordon). I tested about 12,000 natural ways of doing the same
for the Kanade–Russell identities, for Nandi's identities, and for the Agarwal–Andrews "n copies of n" identities. None of
them refines. I also showed that the single pattern which produces both the mod 9 and the mod 12 Kanade–Russell
identities stops working beyond them, so they look like isolated examples rather than the start of an infinite family.

The best positive result is a proved two-colour identity (mod 8). But it turns out to be just two classical identities
(Göllnitz–Gordon and Little Göllnitz) glued together by swapping colours on odd parts. It is correct but not interesting.

## Would people working on partitions cite this?
Mostly no. The negative results are clean and could save someone time, and a specialist might cite them in a sentence
("no refinement of this type exists"). But negative results of this kind are rarely cited, and the positive results are
either trivial or known. The most valuable discovery was a methodological one: my computer search independently rebuilt a
whole infinite family of identities (one for every odd level of the Lie algebra A2(2), with Capparelli's identity as
the first case). This confirms the search tools work at research level, but that family had already been found by Meurman
and Primc in 1999, so it is not new.

## What didn't work
- Plain computer searches over "gap and multiplicity" rules. Every product they find (Rogers–Ramanujan, Göllnitz–Gordon,
  Schur, Capparelli, Kanade–Russell mod 9 and mod 12, the staircase identities 7/7a) is already known. These spaces look
  exhausted, even when searched far more deeply than the original searches.
- Overpartition versions, parity versions, two-colour versions, and "n copies of n" versions: either no identities at
  all, or only known/trivial ones.
- Looking for counts equal to a *sum* of two products: only trivial combinations of known identities.
- Several apparent discoveries were rediscoveries (Kanade–Russell 7/7a; a relabelled Capparelli identity; the
  Meurman–Primc family). I dropped each one once the literature check came back.

## Most promising unfinished idea
**Partition identities for the even levels of A2(2)** (level 6 and up, products modulo 18, 22, …). Level 3 is Capparelli
and level 4 is Nandi. The odd levels are covered by Meurman–Primc via a known duality, but the even levels are not. Nandi's
level-4 rules needed one "long-range" condition, which strongly suggests level 6 will too. My tools can already compute
these rules, including long-range conditions (`src/nandi.py`), and they can check any candidate against the correct
target products (I derived and checked the formula for them). What it would take: a guided search over long-range,
Nandi-style conditions (forbidden gap patterns like "3, 2, 2, …, 2, 3, 0"), combined with local conditions with
period 6. Each candidate takes a fraction of a second to test, so the hard part is designing the search space well, not
the compute.
