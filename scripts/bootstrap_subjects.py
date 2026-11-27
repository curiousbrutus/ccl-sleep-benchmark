#!/usr/bin/env python3
"""Paired subject-level bootstrap for the distillation run.

Usage: python bootstrap_subjects.py [distill_subjects.csv]
Each subject appears once; KD and CE kappas are paired by subject.
"""
import sys
import numpy as np, pandas as pd

path = sys.argv[1] if len(sys.argv) > 1 else "results/results_distill/distill_subjects.csv"
df = pd.read_csv(path)
print(f"file {path} | subjects {len(df)} | folds {df.fold.nunique()}")
for a, b in (("kd_kappa", "ce_kappa"), ("kd_kappa", "teacher_kappa")):
    d = (df[a] - df[b]).to_numpy()
    rng = np.random.default_rng(42)
    boot = np.array([rng.choice(d, size=len(d), replace=True).mean() for _ in range(20000)])
    ci = np.percentile(boot, [2.5, 97.5])
    p = 2 * min((boot <= 0).mean(), (boot >= 0).mean())
    print(f"\n{a} - {b}: mean {d.mean():+.4f} | sd {d.std(ddof=1):.4f} | "
          f"95% CI [{ci[0]:+.4f}, {ci[1]:+.4f}] | P(delta>0) {np.mean(boot>0):.3f} | boot p {p:.3f} | "
          f"wins {int((d>0).sum())}/{len(d)}")
