# Proxy threshold sensitivity (2026-12-01)

A secondary descriptive analysis of the frozen 288-scenario synthetic grid. The original primary threshold of 2 remains unchanged. Ratios are read from the archived CSV, not regenerated from observational spectra.

| Minimum exact/proxy ratio | Scenarios |
|---:|---:|
| 1 | 207 |
| 1.25 | 135 |
| 1.5 | 105 |
| 2 | 39 |
| 2.5 | 12 |
| 3 | 0 |

At the original threshold, 27 of 72 scenarios with intrinsic FWHM 1 km/s and 12 of 72 with FWHM 10 km/s meet the rule; none with 2.5 or 5 km/s do. The equal grid counts are not population probabilities, and scenarios are deterministic rather than independent observations.

Reproduce with `node scripts/proxy-threshold-sensitivity.mjs` and `node --test tests/proxy-threshold-sensitivity.test.mjs`. [Complete result](../research/proxy-threshold-sensitivity.json). Equivalent arithmetic was run on the archived CSV, but standalone Node tests and remote CI are not yet verified. AI-assisted development; no new observational claim.
