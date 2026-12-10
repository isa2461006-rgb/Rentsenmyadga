import math
from pathlib import Path

import matplotlib.pyplot as plt
import pandas as pd

ROOT = Path(__file__).resolve().parents[1]
RESULTS = ROOT / "results" / "superconductivity"
RESULTS.mkdir(parents=True, exist_ok=True)

OMEGA_LOG_CM = 277.8
MU_STAR = 0.115
CM_TO_K = 1.438776877
LAMBDA_VALUES = [0.61, 0.8, 1.0]


def calculate_tc(lam):
    omega_kelvin = OMEGA_LOG_CM * CM_TO_K
    denominator = lam - MU_STAR * (1 + 0.62 * lam)
    if denominator <= 0:
        raise ValueError("Formula outside valid domain")
    exponent = -1.04 * (1 + lam) / denominator
    return omega_kelvin / 1.2 * math.exp(exponent)


rows = [
    {
        "lambda": lam,
        "omega_log_cm-1": OMEGA_LOG_CM,
        "mu_star": MU_STAR,
        "Tc_K": calculate_tc(lam),
    }
    for lam in LAMBDA_VALUES
]

df = pd.DataFrame(rows)
csv_path = RESULTS / "tc-lambda-sensitivity.csv"
png_path = RESULTS / "tc-lambda-sensitivity.png"

df.to_csv(csv_path, index=False)
print(df.to_string(index=False, float_format=lambda value: f"{value:.2f}"))
print(f"\nCSV: {csv_path}")

plt.plot(df["lambda"], df["Tc_K"], marker="o")
plt.xlabel("Electron–phonon coupling, lambda")
plt.ylabel("Predicted Tc (K)")
plt.title("Tc sensitivity to lambda")
plt.grid(True, alpha=0.3)
plt.tight_layout()
plt.savefig(png_path, dpi=160)
plt.close()
print(f"Plot: {png_path}")
