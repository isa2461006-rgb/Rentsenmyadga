# LiC6 superconductivity — current status

## Verified numerical reproduction

Allen–Dynes calculations used the paper's reported lambda and omega_log values.
This is numerical reproduction, not an independent QE calculation.

| System | lambda | omega_log (cm-1) | Recalculated Tc (K) | Paper Tc (K) |
|---|---:|---:|---:|---:|
| Bulk CaC6 | 0.68 | 284.3 | 11.57 | 11.5 |
| Monolayer CaC6 | 0.40 | 309.9 | 1.27 | 1.4 |
| Bulk LiC6 | 0.33 | 715.7 | 0.63 | 0.9 |
| Monolayer LiC6 | 0.61 | 277.8 | 8.17 | 8.1 |

Source values: Profeta, Calandra, and Mauri (2012), DOI: 10.1038/nphys2181.
The calculation uses the simplified Allen–Dynes formula and mu* = 0.115.

## Lambda sensitivity

With omega_log = 277.8 cm-1 and mu* = 0.115 held fixed:

| lambda | Tc (K) |
|---:|---:|
| 0.61 | 8.17 |
| 0.80 | 16.90 |
| 1.00 | 25.85 |

This is a mathematical sensitivity experiment. It does not establish that these
parameter combinations can be realized in a stable material.

## Literature predictions

The paper reports predicted Tc values of 0.9 K for bulk LiC6 and 8.1 K for
monolayer LiC6. The capstone PDF reports 17–18 K for double-sided Li2C6.
These are literature predictions, not experimental measurements or project QE
results.

## QE calculation status

No QE output logs were found. `scripts/prepare_lic6.py` and LiC6 QE input files
have not been generated. No QE calculation has been run.

## Project artifacts

- [[../../scripts/calculate_tc.py]]
- [[../../results/superconductivity/tc-reproduction.csv]]
- [[../../results/superconductivity/tc-lambda-sensitivity.png]]
- [[../../results/superconductivity/reference-tc-comparison.png]]
- [[../../docs/superconductivity/current-status.md]]
