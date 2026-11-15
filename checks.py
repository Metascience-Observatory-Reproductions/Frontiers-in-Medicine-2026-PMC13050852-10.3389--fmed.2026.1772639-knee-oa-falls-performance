"""Consistency checks on Supplementary Table 1 that need no generator for the paper-side numbers.

Prints numbered results; section 7 re-runs the generator only to show the effect of the rescaling step.
"""

import csv
from pathlib import Path

import numpy as np
from scipy import stats

HERE = Path(__file__).resolve().parent
CSV = HERE / "Frontiers-in-Medicine-2026-PMC13050852-10.3389--fmed.2026.1772639-knee-oa-falls-performance.csv"
N = 64

# printed (mean, SD, decimals), faller / non-faller, and printed P-value
PRINTED = {
    "Age": ((74.21, 5.34), (71.13, 4.76), 0.002, 2),
    "BMI": ((29.83, 4.12), (27.56, 3.77), 0.005, 2),
    "Comorbidities": ((2.18, 1.01), (1.67, 0.88), 0.001, 2),
    "IPAQ_MET": ((1020.45, 345.18), (1213.67, 389.26), 0.029, 2),
    "FES_I": ((32.45, 5.89), (26.71, 4.94), 0.000, 2),
    "30s_CST": ((10.38, 2.71), (12.75, 2.93), 0.001, 2),
    "FSST": ((15.62, 4.85), (12.08, 3.91), 0.003, 2),
    "Gait_Speed": ((0.83, 0.18), (1.07, 0.21), 0.0005, 2),   # printed "<0.001"
    "TUG": ((13.48, 2.95), (10.87, 2.46), 0.0005, 2),         # "<0.001"
    "TUG_DT": ((17.90, 3.42), (13.42, 3.10), 0.0005, 2),
    "FGA": ((16.45, 4.16), (20.71, 3.87), 0.0005, 2),
    "SPPB": ((6.83, 1.42), (8.75, 1.64), 0.0005, 2),
    "WOMAC": ((59.37, 10.34), (46.23, 9.78), 0.0005, 2),
}
PRINTED_P_IS_BOUND = {"Gait_Speed", "TUG", "TUG_DT", "FGA", "SPPB", "WOMAC"}   # printed as < 0.001

with open(CSV, newline="", encoding="utf-8") as f:
    rows = list(csv.DictReader(f))
cols = list(PRINTED)
X = {c: np.array([float(r[c]) for r in rows]) for c in cols}
G = np.array([r["Group"] for r in rows])
fal, non = G == "Faller", G == "Non-Faller"

print("1. Sheet means and SDs (n = 64 + 64) against the printed Table 1 / Table 2 values")
n_ok = 0
for c in cols:
    for g, (m, s) in zip((fal, non), PRINTED[c][:2]):
        mm, ss = X[c][g].mean(), X[c][g].std(ddof=1)
        ok = round(mm, 2) == round(m, 2) and abs(round(ss, 2) - s) < 0.0051
        n_ok += ok
        if not ok:
            print(f"   differs: {c} sheet {mm:.3f} +- {ss:.3f}, printed {m} +- {s}")
print(f"   {n_ok} of 26 group means and SDs equal the printed values to the printed decimals")

print("2. Group comparisons recomputed from the sheet (independent t-test, equal variances)")
n_p = 0
for c in cols:
    t, p = stats.ttest_ind(X[c][fal], X[c][non])
    pw = stats.ttest_ind(X[c][fal], X[c][non], equal_var=False)[1]
    pr = PRINTED[c][2]
    if c in PRINTED_P_IS_BOUND:
        ok = p < 0.001
    else:
        ok = round(p, 3) == pr
    n_p += ok
    print(f"   {c:14s} t = {t:7.3f}  p = {p:.4g} (Welch {pw:.4g})   printed {'<0.001' if c in PRINTED_P_IS_BOUND else format(pr, '.3f')}  {'agree' if ok else 'DIFFER'}")
print(f"   {n_p} of 13 p-values agree with the printed ones")

print("3. Value pattern against the scales the Metadata sheet describes")
for c, note in (("Comorbidities", "count"), ("FES_I", "score out of 64, integer scale"), ("30s_CST", "repetitions"),
                ("FGA", "score out of 30, integer scale"), ("SPPB", "score out of 12, integer scale"),
                ("WOMAC", "score out of 96, integer scale")):
    v = X[c]
    print(f"   {c:14s} ({note}): {int((v != np.round(v)).sum())} of {len(v)} values are not whole numbers; "
          f"min {v.min():.2f}, max {v.max():.2f}")
print(f"   SPPB above 12: {int((X['SPPB'] > 12).sum())}; FGA above 30: {int((X['FGA'] > 30).sum())}; "
      f"negative values in any column: {sum(int((v < 0).sum()) for v in X.values())}")
print(f"   all 1664 values have at most 2 decimals: {all(abs(v - np.round(v, 2)).max() < 1e-9 for v in X.values())}")

print("4. Correlations between columns (13 columns, pooled over the 128 rows and within each group)")
M = np.column_stack([X[c] for c in cols])
def offdiag(m):
    r = np.corrcoef(m, rowvar=False); iu = np.triu_indices(r.shape[0], 1)
    return r, r[iu]
r_all, o_all = offdiag(M)
r_f, o_f = offdiag(M[fal]); r_n, o_n = offdiag(M[non])
print(f"   pooled: median |r| {np.median(abs(o_all)):.3f}, max |r| {abs(o_all).max():.3f}")
print(f"   fallers only: median |r| {np.median(abs(o_f)):.3f}, max |r| {abs(o_f).max():.3f}; "
      f"non-fallers only: median |r| {np.median(abs(o_n)):.3f}, max |r| {abs(o_n).max():.3f}")
print(f"   with n = 64, |r| > 0.25 is p < 0.05 (about 4 of 78 pairs expected by chance); pairs above that: "
      f"{int((abs(o_f) > 0.25).sum())} of {len(o_f)} (fallers), {int((abs(o_n) > 0.25).sum())} of {len(o_n)} (non-fallers)")
i, j = cols.index("FSST"), cols.index("TUG_DT")
print(f"   FSST vs TUG_DT within fallers r = {r_f[i, j]:.3f}, within non-fallers r = {r_n[i, j]:.3f}")

print("5. Table 3 (logistic regression) refitted on the sheet: FSST, TUG_DT, FES_I, SPPB, FGA -> fall status")
pred = ["FSST", "TUG_DT", "FES_I", "SPPB", "FGA"]
A = np.column_stack([np.ones(len(G))] + [X[c] for c in pred]); y = fal.astype(float)
beta = np.zeros(A.shape[1])
for _ in range(100):
    p = 1 / (1 + np.exp(-A @ beta)); W = p * (1 - p)
    step = np.linalg.solve(A.T @ (A * W[:, None]), A.T @ (y - p)); beta += step
    if abs(step).max() < 1e-10: break
p = 1 / (1 + np.exp(-A @ beta)); cov = np.linalg.inv(A.T @ (A * (p * (1 - p))[:, None]))
se = np.sqrt(np.diag(cov))
ll = np.sum(y * np.log(p) + (1 - y) * np.log(1 - p)); ll0 = len(y) * (0.5 * np.log(0.5) * 2)
cs = 1 - np.exp(2 * (ll0 - ll) / len(y)); nk = cs / (1 - np.exp(2 * ll0 / len(y)))
printed_or = {"FSST": (1.21, 0.008), "TUG_DT": (1.35, 0.001), "FES_I": (1.11, 0.007), "SPPB": (0.82, 0.005), "FGA": (0.88, 0.002)}
for k, c in enumerate(pred, start=1):
    pv = 2 * stats.norm.sf(abs(beta[k] / se[k]))
    print(f"   {c:7s} OR = {np.exp(beta[k]):.2f} (95% CI {np.exp(beta[k] - 1.96 * se[k]):.2f}-{np.exp(beta[k] + 1.96 * se[k]):.2f}), "
          f"p = {pv:.3f}   printed OR {printed_or[c][0]}")
print(f"   Nagelkerke R2 = {nk:.3f}   printed 0.47")

print("6. Table 4 (PCA, varimax) recomputed on the sheet for its 7 variables")
v7 = ["FSST", "TUG_DT", "FES_I", "FGA", "SPPB", "30s_CST", "Gait_Speed"]
Z = np.column_stack([X[c] for c in v7]); R = np.corrcoef(Z, rowvar=False)
ev, evec = np.linalg.eigh(R); o = np.argsort(ev)[::-1]; ev, evec = ev[o], evec[:, o]
L = evec[:, :3] * np.sqrt(ev[:3])
def varimax(L, it=500):
    p, k = L.shape; Rm = np.eye(k); d = 0
    for _ in range(it):
        Lr = L @ Rm
        u, s, vt = np.linalg.svd(L.T @ (Lr ** 3 - Lr @ np.diag((Lr ** 2).sum(0)) / p))
        Rm = u @ vt; dn = s.sum()
        if dn < d * (1 + 1e-9): break
        d = dn
    return L @ Rm
Lr = varimax(L)
print("   eigenvalues of the 7x7 correlation matrix:", " ".join(f"{e:.2f}" for e in ev))
print(f"   share of variance in the first 3 components: {ev[:3].sum() / 7:.2f}")
printed_max = {"FSST": 0.78, "TUG_DT": 0.74, "FES_I": 0.87, "FGA": 0.81, "SPPB": 0.76, "30s_CST": 0.82, "Gait_Speed": 0.70}
print("   largest |loading| per variable after varimax, recomputed vs printed in Table 4:")
for c, row in zip(v7, Lr):
    print(f"     {c:11s} {np.max(abs(row)):.2f}   printed {printed_max[c]:.2f}")

print("7. What the rescaling step does (seed-42 stream, 64-draw blocks, column by column)")
np.random.seed(42)
plain = rescaled = 0
mx_mean = mx_sd = 0.0
for c in cols:
    for k, g in enumerate((fal, non)):
        m, s = PRINTED[c][k]
        z = np.random.normal(0, 1, N)
        mx_mean = max(mx_mean, abs(z.mean())); mx_sd = max(mx_sd, abs(z.std(ddof=1) - 1))
        plain += int((np.round(m + s * z, 2) == X[c][g]).sum())
        zz = (z - z.mean()) / z.std(ddof=1)
        rescaled += int((np.round(m + s * zz, 2) == X[c][g]).sum())
print(f"   raw draws, value = mean + SD*z:                 {plain} of 1664 cells equal the sheet")
print(f"   draws rescaled to sample mean 0 / SD 1 first:   {rescaled} of 1664 cells equal the sheet")
print(f"   raw 64-draw blocks: largest |mean| {mx_mean:.2f}, largest |SD - 1| {mx_sd:.2f}")
