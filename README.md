# findformula5 — searching for new Rogers–Ramanujan-type partition identities

This repository records an autonomous computer-assisted research run looking for new partition identities of
Rogers–Ramanujan type (two different ways of counting partitions that always agree, or a partition count equal to an
infinite product).

**This work was carried out by an AI system (Claude, by Anthropic), directed by the repository owner.**
All claims are labelled honestly (proved / verified numerically / negative result / known); see `results/`.

- `SUMMARY.md` — plain-English summary of what was found and what was not.
- `results/RESULTS.md` — exact statements, proofs, evidence.
- `results/NOVELTY.md` — novelty verdicts with the literature checked.
- `known/` — map of known identities and of search spaces already swept.
- `verify_all.py` — re-checks every claimed identity numerically from scratch (`python3 verify_all.py`).
- `src/` — search engines (transfer-matrix generating functions for partition rules, product detection,
  refinement tests, n-colour and Nandi-rule implementations), `data/` raw search output, `logs/` run logs.
- `CLAUDE.md` — the original brief and the full progress log of the run.
