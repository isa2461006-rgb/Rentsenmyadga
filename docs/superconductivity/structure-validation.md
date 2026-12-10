# LiC6 structure validation

Status: CIF geometry checks passed. No QE input generated; no QE calculation run.

| Structure | Formula | Atoms | a = b (A) | c (A) | gamma (deg) | Li–graphene height (A) | Li–C distances (A) |
|---|---|---:|---:|---:|---:|---:|---:|
| Monolayer LiC6 | LiC6 | 7 | 4.260 | 20.000 | 120 | 1.830 | 2.3163 (six equal distances) |
| Bulk LiC6 | LiC6 | 7 | 4.290 | 3.660 | 120 | 1.830 | 2.3225 (six equal distances) |

The carbon fractional coordinates and lithium hollow-site coordinate were taken
from the capstone PDF. The 20.0 A monolayer cell height is an educational
starting value; vacuum convergence has not been checked.

Pymatgen reported that fractional coordinates were rounded to ideal values to
avoid finite-precision issues while parsing the CIF. The composition and
geometry assertions passed for both structures.

Validated files:
- `runs/superconductivity/mono-lic6/structure.cif`
- `runs/superconductivity/bulk-lic6/structure.cif`
- `runs/superconductivity/structure-manifest.json`

This validates structure files only. It does not validate QE input settings,
pseudopotential suitability, or calculated scientific results.
