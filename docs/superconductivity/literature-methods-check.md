# LiC6 literature methods check

Status: Literature notes only. No QE input generated and no calculation run.

## Reported in Profeta, Calandra, and Mauri (2012)

- Method: density functional theory in the local density approximation (LDA).
- Pseudopotentials: norm-conserving.
- Plane-wave cutoff: 65 Ry.
- Structures were relaxed using atomic forces and unit-cell stress.
- Monolayer LiC6:
  - lattice parameter a = 4.26 Å
  - Li–graphene distance h = 1.83 Å
  - electron k-grid = 14 x 14
  - phonon q-grid = 12 x 12
  - EPC electron k-grid up to 40 x 40
- Bulk LiC6:
  - lattice parameter a = 4.29 Å
  - Li–graphene distance h = 1.83 Å
  - electron k-grid = 12 x 12 x 10
  - phonon q-grid = 6 x 6 x 6
  - EPC electron k-grid = 30 x 30 x 25

## Training value; not confirmed by the paper

- Monolayer c = 20.0 Å is an educational starting value from the capstone PDF.
  Treat it as an assumption to verify, including vacuum convergence.
- The candidate UPF files in this project have recorded hashes, but their
  scientific suitability and approval have not been established.

## Reported results; reference values only

- Bulk LiC6: electron–phonon coupling lambda = 0.33; estimated Tc = 0.9 K.
- Monolayer LiC6: electron–phonon coupling lambda = 0.61; estimated Tc = 8.1 K.
- These are published reference results, not results calculated in this project.

## Source

Profeta, Calandra, and Mauri, “Phonon-mediated superconductivity in graphene
by lithium deposition,” Nature Physics 8 (2012), DOI: 10.1038/nphys2181.
Methods and Table 1: https://www-old.mpi-halle.mpg.de/mpi/publi/pdf/10633_12.pdf

## Next review

Compare these reported settings with the capstone instructions and obtain
instructor approval of the exact calculation manifest before running QE.

## Lab 1 progress

- Steps 3-1 to 3-3: literature parameters and LiC6 structure notes recorded.
- Step 3-4: not completed. The PDF code sample is incomplete at the `&CONTROL` template.
- `scripts/prepare_lic6.py`: not present.
- `mono-lic6` and `bulk-lic6`: no QE input files generated.
- No QE calculation has been run.
- Next: obtain and review the complete Step 3-4 code/input settings before generating files.
