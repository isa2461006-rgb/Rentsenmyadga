import json
import math
from pathlib import Path

from pymatgen.core import Lattice, Structure

ROOT = Path(__file__).resolve().parents[1]
BASE = ROOT / "runs" / "superconductivity"

# Fractional in-plane carbon coordinates listed in the capstone PDF.
CARBON = [
    (1 / 3, 0),
    (1 / 3, 1 / 3),
    (0, 1 / 3),
    (2 / 3, 0),
    (2 / 3, 2 / 3),
    (0, 2 / 3),
]

SYSTEMS = [
    {
        "name": "mono-lic6",
        "a_angstrom": 4.26,
        "c_angstrom": 20.0,
        "h_angstrom": 1.83,
        "cell_height_note": "Educational starting value; vacuum convergence not checked.",
        "scf_grid": [14, 14, 1],
        "phonon_q_grid": [12, 12, 1],
        "epc_k_grid": "up to 40 x 40 x 1",
    },
    {
        "name": "bulk-lic6",
        "a_angstrom": 4.29,
        "c_angstrom": 3.66,
        "h_angstrom": 1.83,
        "cell_height_note": "c = 2h for the alpha-alpha stacking described in the capstone.",
        "scf_grid": [12, 12, 10],
        "phonon_q_grid": [6, 6, 6],
        "epc_k_grid": [30, 30, 25],
    },
]

manifest = {
    "status": "Structure files only; no QE input generated and no calculation run.",
    "source": "Capstone PDF structure section; paper DOI 10.1038/nphys2181",
    "structure": "six C atoms plus one Li at the hollow site",
    "nat": 7,
    "ntyp": 2,
    "known_settings": {
        "functional": "LDA",
        "pseudopotential_type": "norm-conserving",
        "ecutwfc_ry": 65,
    },
    "missing_qe_settings": [
        "ecutrho",
        "nbnd",
        "smearing type and width",
        "DOS k-grid",
        "other stage-specific QE input settings",
    ],
    "systems": [],
}

for item in SYSTEMS:
    folder = BASE / item["name"]
    cif_path = folder / "structure.cif"
    if cif_path.exists():
        raise FileExistsError(f"Will not overwrite existing file: {cif_path}")

    folder.mkdir(parents=True, exist_ok=True)

    a = item["a_angstrom"]
    c = item["c_angstrom"]
    h = item["h_angstrom"]

    # Hexagonal cell with a=b and gamma=120 degrees.
    lattice = Lattice([
        [a, 0.0, 0.0],
        [-a / 2, a * math.sqrt(3) / 2, 0.0],
        [0.0, 0.0, c],
    ])

    z_c = 0.5
    z_li = (z_c + h / c) % 1.0
    species = ["C"] * 6 + ["Li"]
    coords = [(x, y, z_c) for x, y in CARBON]
    coords.append((0.0, 0.0, z_li))

    structure = Structure(lattice, species, coords)
    structure.to(filename=str(cif_path))

    manifest["systems"].append({
        **item,
        "nat": len(structure),
        "cif": str(cif_path.relative_to(ROOT)),
        "qe_input_generated": False,
    })
    print(f"Prepared structure: {cif_path} ({len(structure)} atoms)")

manifest_path = BASE / "structure-manifest.json"
if manifest_path.exists():
    raise FileExistsError(f"Will not overwrite existing file: {manifest_path}")

BASE.mkdir(parents=True, exist_ok=True)
manifest_path.write_text(json.dumps(manifest, indent=2), encoding="utf-8")
print(f"Manifest: {manifest_path}")
print("No QE input was generated; no QE calculation was run.")
