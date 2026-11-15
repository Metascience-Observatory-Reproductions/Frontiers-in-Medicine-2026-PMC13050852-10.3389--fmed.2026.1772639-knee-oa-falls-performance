"""Regenerate Supplementary Table 1 (sheet "RawData") of Alkhamis et al. 2026 with NumPy only.

Recipe (one program, one seed, draws in order):

    np.random.seed(42)
    for column in [Age, BMI, ..., WOMAC]:            # the 13 sheet columns, left to right
        for group in [Faller, Non-Faller]:           # 64 rows each
            x = np.random.normal(0, 1, 64)           # consecutive stream positions
            x = (x - x.mean()) / x.std(ddof=1)       # rescale to sample mean 0, SD 1
            x = round(MEAN + SD * x, 2)              # MEAN and SD as printed in Table 1 / Table 2

MEAN and SD are the group means and SDs the paper prints in its Tables 1 and 2 (listed below).
Writes compare.csv (published, generated, diff for each cell) and exits non-zero unless every
cell of the sheet equals the generated value rounded to 2 decimals.
"""

import csv
import sys
from pathlib import Path

import numpy as np

HERE = Path(__file__).resolve().parent
CSV = HERE / "Frontiers-in-Medicine-2026-PMC13050852-10.3389--fmed.2026.1772639-knee-oa-falls-performance.csv"

# column -> ((faller mean, SD), (non-faller mean, SD)) exactly as printed in the paper
# (Table 1: Age, BMI, Comorbidities, IPAQ_MET, FES_I; Table 2: the other columns)
PRINTED = {
    "Age": ((74.21, 5.34), (71.13, 4.76)),
    "BMI": ((29.83, 4.12), (27.56, 3.77)),
    "Comorbidities": ((2.18, 1.01), (1.67, 0.88)),
    "IPAQ_MET": ((1020.45, 345.18), (1213.67, 389.26)),
    "FES_I": ((32.45, 5.89), (26.71, 4.94)),
    "30s_CST": ((10.38, 2.71), (12.75, 2.93)),
    "FSST": ((15.62, 4.85), (12.08, 3.91)),
    "Gait_Speed": ((0.83, 0.18), (1.07, 0.21)),
    "TUG": ((13.48, 2.95), (10.87, 2.46)),
    "TUG_DT": ((17.90, 3.42), (13.42, 3.10)),
    "FGA": ((16.45, 4.16), (20.71, 3.87)),
    "SPPB": ((6.83, 1.42), (8.75, 1.64)),
    "WOMAC": ((59.37, 10.34), (46.23, 9.78)),
}
GROUPS = ("Faller", "Non-Faller")
N = 64


def main():
    with open(CSV, newline="", encoding="utf-8") as f:
        rows = list(csv.DictReader(f))
    assert len(rows) == 2 * N, len(rows)
    for i, r in enumerate(rows):
        assert r["Group"] == GROUPS[i // N], (i, r["Group"])

    np.random.seed(42)
    generated = {}
    for col, params in PRINTED.items():
        parts = []
        for mean, sd in params:
            x = np.random.normal(0, 1, N)
            x = (x - x.mean()) / x.std(ddof=1)
            parts.append(mean + sd * x)
        generated[col] = np.concatenate(parts)

    header = ["row", "Group"]
    for col in PRINTED:
        header += [f"{col}_published", f"{col}_generated", f"{col}_diff"]
    n_ok = n_all = 0
    bad = []
    out = []
    for i, r in enumerate(rows):
        line = [r["row"], r["Group"]]
        for col in PRINTED:
            pub = float(r[col])
            gen = float(generated[col][i])
            d = pub - gen
            ok = abs(pub - round(gen, 2)) < 1e-9
            n_all += 1
            n_ok += ok
            if not ok:
                bad.append((r["row"], col, pub, gen))
            line += [r[col], repr(gen), "0" if d == 0 else f"{d:.2e}"]
        out.append(line)
    with open(HERE / "compare.csv", "w", newline="", encoding="utf-8") as f:
        w = csv.writer(f)
        w.writerow(header)
        w.writerows(out)

    for b in bad[:10]:
        print("MISMATCH row %s %s published %r generated %r" % b)
    print(f"{n_ok} of {n_all} published cells reproduced (13 columns x 2 groups x 64 rows; "
          f"generated rounded to 2 decimals equals the sheet value).")
    return 0 if n_ok == n_all else 1


if __name__ == "__main__":
    sys.exit(main())
