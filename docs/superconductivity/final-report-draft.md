# LiC6 Superconductivity Capstone — Draft Report

Status: Partial report. No independent QE calculation has been completed.

## Research question

Why can monolayer LiC6 have a higher predicted superconducting critical
temperature than bulk LiC6?

## Numerical reproduction

The simplified Allen–Dynes formula was evaluated using the lambda and
omega_log values reported by Profeta, Calandra, and Mauri (2012), with
mu* = 0.115.

| System | lambda | omega_log (cm-1) | Recalculated Tc (K) | Paper Tc (K) |
|---|---:|---:|---:|---:|
| Bulk CaC6 | 0.68 | 284.3 | 11.57 | 11.5 |
| Monolayer CaC6 | 0.40 | 309.9 | 1.27 | 1.4 |
| Bulk LiC6 | 0.33 | 715.7 | 0.63 | 0.9 |
| Monolayer LiC6 | 0.61 | 277.8 | 8.17 | 8.1 |

These are numerical reproductions from published parameters. They are not
independent first-principles results.

## Lambda sensitivity

With omega_log = 277.8 cm-1 and mu* = 0.115 held fixed:

| lambda | Calculated Tc (K) |
|---:|---:|
| 0.61 | 8.17 |
| 0.80 | 16.90 |
| 1.00 | 25.85 |

The simplified model predicts a nonlinear increase in Tc as lambda increases.
This parameter sweep does not show that these values can be realized in a
structurally stable material.

## QE calculation status

No QE output logs were found. The `prepare_lic6.py` generator and LiC6 QE
input files are absent. No QE executable was run, so this project has no
independent LiC6 band structure, DOS, phonon, or EPC results.

## Artifacts

- `results/superconductivity/tc-reproduction.csv`
- `results/superconductivity/tc-comparison.png`
- `results/superconductivity/tc-lambda-sensitivity.csv`
- `results/superconductivity/tc-lambda-sensitivity.png`
- `results/superconductivity/reference-tc-comparison.png`
- `tests/test_tc.py` — 1 test passed

## Limitations and next work

The numerical reproduction uses rounded literature parameters and a
simplified Allen–Dynes formula. The QE input generator shown in the capstone
PDF is incomplete, and required QE settings are not provided in the extracted
instructions. Therefore, no QE results are claimed. Independent QE work
requires complete, reviewed input settings and approval before execution.

## Reference

Profeta, G., Calandra, M., and Mauri, F. “Phonon-mediated superconductivity in
graphene by lithium deposition.” Nature Physics 8 (2012), 131–134.
DOI: 10.1038/nphys2181.
