from pathlib import Path

import matplotlib.pyplot as plt

ROOT = Path(__file__).resolve().parents[1]
RESULTS = ROOT / "results" / "superconductivity"
RESULTS.mkdir(parents=True, exist_ok=True)

materials = ["Bulk LiC6", "Monolayer LiC6", "Double-sided Li2C6"]
tc_k = [0.9, 8.1, 17.5]  # Published predictions; Li2C6 is midpoint of 17–18 K.

fig, ax = plt.subplots(figsize=(8, 5))
bars = ax.bar(materials, tc_k, color=["#7f8c8d", "#3498db", "#e67e22"])

ax.set_ylabel("Reported predicted Tc (K)")
ax.set_title("Literature predictions — not project QE results")
ax.bar_label(bars, fmt="%.1f K", padding=4)
ax.set_ylim(0, 20)
fig.tight_layout()

output = RESULTS / "reference-tc-comparison.png"
fig.savefig(output, dpi=160)
plt.close(fig)

print("Published reference predictions only:")
for material, tc in zip(materials, tc_k):
    print(f"{material}: {tc:.1f} K")
print(f"Plot: {output}")
