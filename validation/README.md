# UMAI Validation

To say the unit "works", we must define **what** it has to demonstrate. UMAI is validated against three falsifiable hypotheses:

- **H1 — Reliability:** two independent evaluators score `E` consistently (`kappa ≥ 0.7`).
- **H2 — Discriminant validity:** `A = min(C, E)` separates comprehended from non-comprehended advances better than `C` alone (higher AUC).
- **H3 — Added value:** `D = C − E` detects advances that `C` overcounts (high `C` with low comprehension).

## Two levels of evidence

| Level | What it proves | Tool |
|---|---|---|
| Internal | Consistency and discrimination of the design | `simulate.py` |
| Real | Empirical validity with people | `pilot-protocol.md` |

## How to run the simulation

```bash
python3 validation/simulate.py
```

It writes `validation/results/results.json` and one CSV per scenario. Fixed seed (`20261212`, `N=400`), so it is reproducible.

## Simulation results

| Scenario | kappa(E) | AUC(C) | AUC(A) | C overcount | Corrected by A |
|---|---|---|---|---|---|
| Decoupled | 0.859 | 0.477 | **0.985** | 62.0% | 99.0% |
| Coupled | 0.862 | 0.988 | 0.983 | 23.0% | 89.5% |

- **H1:** met in both scenarios (`kappa > 0.7`).
- **H2:** when capability does not guarantee comprehension (*decoupled*), `C` is near chance (`AUC 0.477`) while `A` discriminates almost perfectly (`AUC 0.985`). When they move together (*coupled*), `A` does not hurt `C`.
- **H3:** most non-comprehended advances had `C ≥ 75`; `A` stops counting them in 89–99% of cases.

## Warning (updated in v0.2)

The simulation is an **internal-consistency and sanity check, not evidence of validity**. The latent non-comprehension label is read almost directly by the raters' scores, so the decoupled-scenario AUC of `A` is near-tautological, and in that scenario `C` is independent of the label by construction. The v0.2 real-pilot protocol is in `../pilot/`.

Original note:

The simulation **encodes the premise** of the framework (capability can grow without comprehension). It verifies that the internal logic works and that the unit adds signal exactly in the case it was designed for, but it does **not** prove the real-world prevalence of that case. That proof is the human-rater pilot: see `pilot-protocol.md`.

## Next step

Run the pilot with 10–20 real advances and two evaluators. If `AUC(A) ≤ AUC(C)` or `kappa < 0.7`, the unit must be redesigned or recalibrated.
