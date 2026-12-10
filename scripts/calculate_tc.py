import math
from pathlib import Path

import pandas as pd
import matplotlib.pyplot as plt

ROOT = Path(__file__).resolve().parents[1]
RESULTS = ROOT / "results" / "superconductivity"
RESULTS.mkdir(parents=True, exist_ok=True)

CM_TO_K = 1.438776877
MU_STAR = 0.115


def calculate_tc(lam, omega_cm, mu=MU_STAR):
    if lam <= 0 or omega_cm <= 0:
        raise ValueError("Invalid physical parameters")

    omega_kelvin = omega_cm * CM_TO_K
    denominator = lam - mu * (1 + 0.62 * lam)

    if denominator <= 0:
        raise ValueError("Formula outside valid domain")

    exponent = -1.04 * (1 + lam) / denominator
    return omega_kelvin / 1.2 * math.exp(exponent)


# Literature values from Table 1 of the paper.
materials = [
    ("Bulk CaC6", 0.68, 284.3, 11.5),
    ("Mono CaC6", 0.40, 309.9, 1.4),
    ("Bulk LiC6", 0.33, 715.7, 0.9),
    ("Mono LiC6", 0.61, 277.8, 8.1),
]

rows = []
for name, lam, omega_cm, paper_tc in materials:
    calculated_tc = calculate_tc(lam, omega_cm)
    rows.append({
        "material": name,
        "lambda": lam,
        "omega_log_cm-1": omega_cm,
        "paper_Tc_K": paper_tc,
        "calculated_Tc_K": calculated_tc,
        "absolute_difference_K": abs(calculated_tc - paper_tc),
    })

df = pd.DataFrame(rows)
csv_path = RESULTS / "tc-reproduction.csv"
png_path = RESULTS / "tc-comparison.png"

df.to_csv(csv_path, index=False)
print(df.to_string(index=False, float_format=lambda value: f"{value:.2f}"))
print(f"\nCSV: {csv_path}")
print(f"Plot: {png_path}")

x = range(len(df))
width = 0.38

fig, ax = plt.subplots(figsize=(9, 5))
ax.bar([i - width / 2 for i in x], df["paper_Tc_K"],
       width, label="Paper")
ax.bar([i + width / 2 for i in x], df["calculated_Tc_K"],
       width, label="Simplified Allen-Dynes")

ax.set_ylabel("Critical temperature, Tc (K)")
ax.set_title("Published and recalculated Tc values")
ax.set_xticks(list(x), df["material"], rotation=15, ha="right")
ax.legend()
fig.tight_layout()
fig.savefig(png_path, dpi=160)
plt.close(fig)
