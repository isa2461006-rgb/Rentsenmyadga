from pathlib import Path

from pymatgen.core import Structure

ROOT = Path(__file__).resolve().parents[1]
BASE = ROOT / "runs" / "superconductivity"

for name, expected_a, expected_c, expected_h in [
    ("mono-lic6", 4.26, 20.0, 1.83),
    ("bulk-lic6", 4.29, 3.66, 1.83),
]:
    path = BASE / name / "structure.cif"
    structure = Structure.from_file(path)
    amounts = structure.composition.get_el_amt_dict()

    li_indices = [
        i for i, site in enumerate(structure)
        if site.specie.symbol == "Li"
    ]
    c_indices = [
        i for i, site in enumerate(structure)
        if site.specie.symbol == "C"
    ]

    li_index = li_indices[0]
    li_c_distances = [
        structure.get_distance(li_index, i) for i in c_indices
    ]
    z_li = structure[li_index].frac_coords[2]
    z_c = structure[c_indices[0]].frac_coords[2]
    dz = abs(z_li - z_c)
    vertical_separation = min(dz, 1 - dz) * structure.lattice.c

    a, b, c = structure.lattice.abc
    alpha, beta, gamma = structure.lattice.angles

    assert len(structure) == 7, f"{name}: expected 7 atoms"
    assert amounts == {"C": 6.0, "Li": 1.0}, f"{name}: wrong composition"
    assert abs(a - expected_a) < 1e-4 and abs(b - expected_a) < 1e-4
    assert abs(c - expected_c) < 1e-4
    assert abs(gamma - 120.0) < 1e-4
    assert abs(vertical_separation - expected_h) < 1e-4
    assert max(li_c_distances) - min(li_c_distances) < 1e-4

    print(f"\n{name}: PASS")
    print(f"  formula: {structure.composition.reduced_formula}")
    print(f"  atoms: {len(structure)}")
    print(f"  a, b, c (A): {a:.3f}, {b:.3f}, {c:.3f}")
    print(f"  angles (deg): {alpha:.1f}, {beta:.1f}, {gamma:.1f}")
    print(f"  Li-to-six-C distances (A): "
          f"{min(li_c_distances):.4f}–{max(li_c_distances):.4f}")
    print(f"  vertical Li–graphene separation (A): "
          f"{vertical_separation:.3f}")

print("\nBoth CIF structures passed these geometry checks.")
