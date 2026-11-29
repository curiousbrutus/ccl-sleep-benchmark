#!/usr/bin/env python3
"""Generate publication figures from the real result files.

Inputs (relative to the ML folder):
  results/results/baseline_eegnet_folds.csv
  results/results_distill/distill_folds.csv
  results/results_distill/distill_subjects.csv
  results/results_robust/robustness_folds.csv
Outputs: figures/*.pdf and *.png
"""
import os
from pathlib import Path
import numpy as np, pandas as pd
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import FancyBboxPatch, FancyArrowPatch

ML = Path("../../ML").resolve()
FIG = Path("figures"); FIG.mkdir(exist_ok=True)

# Okabe-Ito colourblind-safe palette
BLUE, ORANGE, GREEN, VERM, SKY, YELLOW, GREY = "#0072B2", "#E69F00", "#009E73", "#D55E00", "#56B4E9", "#F0E442", "#7F7F7F"
plt.rcParams.update({
    "font.size": 8, "axes.titlesize": 9, "axes.labelsize": 8,
    "xtick.labelsize": 7, "ytick.labelsize": 7, "legend.fontsize": 7,
    "figure.dpi": 150, "savefig.dpi": 300, "axes.spines.top": False, "axes.spines.right": False,
})

def save(fig, name):
    fig.tight_layout()
    fig.savefig(FIG / f"{name}.pdf", bbox_inches="tight")
    fig.savefig(FIG / f"{name}.png", bbox_inches="tight", dpi=300)
    plt.close(fig)
    print("saved", name)

# ---------------- Fig 1: pipeline ----------------
fig, ax = plt.subplots(figsize=(7.2, 2.4)); ax.axis("off"); ax.set_xlim(0, 10); ax.set_ylim(0, 3)
boxes = [
    (0.15, 1.0, 1.55, 1.0, "Sleep-EDF\nFpz-Cz, 100 Hz", BLUE),
    (2.1, 1.0, 1.55, 1.0, "30 s epochs\n5 stages", SKY),
    (4.05, 1.0, 1.7, 1.0, "Subject-wise\n5-fold split", GREEN),
    (6.15, 1.0, 1.55, 1.0, "EEGNet-8,2\n4,789 params", ORANGE),
    (8.1, 1.0, 1.65, 1.0, "Metrics\nκ, F1, ECE, INT8", VERM),
]
for x, y, w, h, t, c in boxes:
    ax.add_patch(FancyBboxPatch((x, y), w, h, boxstyle="round,pad=0.04,rounding_size=0.08",
                                fc="white", ec=c, lw=1.4))
    ax.text(x + w/2, y + h/2, t, ha="center", va="center", fontsize=7.2)
for x0, x1 in [(1.72, 2.08), (3.67, 4.03), (5.77, 6.13), (7.72, 8.08)]:
    ax.add_patch(FancyArrowPatch((x0, 1.5), (x1, 1.5), arrowstyle="-|>", mutation_scale=8, color=GREY, lw=1.0))
ax.text(5.0, 2.55, "Leakage-controlled single-channel sleep-staging benchmark", ha="center", fontsize=8.5, weight="bold")
ax.text(5.0, 0.45, "Three studies: baseline · teacher→student distillation · corruption robustness",
        ha="center", fontsize=7, color=GREY)
save(fig, "fig1_pipeline")

# ---------------- Fig 2: baseline ----------------
base = pd.read_csv(ML / "results/results/baseline_eegnet_folds.csv")
fig, axs = plt.subplots(1, 2, figsize=(7.2, 2.6), gridspec_kw={"width_ratios": [1.2, 1]})
ax = axs[0]
x = np.arange(len(base)); w = 0.38
ax.bar(x - w/2, base["kappa"], w, color=BLUE, label="κ quadratic-weighted")
ax.bar(x + w/2, base["kappa_unweighted"], w, color=SKY, label="κ unweighted")
ax.set_xticks(x); ax.set_xticklabels([f"F{i}" for i in base["fold"]])
ax.set_ylim(0, 1); ax.set_ylabel("Cohen's κ"); ax.set_title("Per-fold baseline performance")
ax.axhline(base["kappa_unweighted"].mean(), color=GREY, ls="--", lw=0.8,
           label=f"mean unweighted {base['kappa_unweighted'].mean():.3f}")
ax.set_ylim(0, 1.15)
ax.legend(loc="upper center", ncol=3, frameon=False, fontsize=6.2)
ax = axs[1]
classes = ["W", "N1", "N2", "N3", "REM"]; counts = [37410, 1240, 9200, 2981, 3756]
ax.bar(classes, counts, color=[BLUE, VERM, GREEN, SKY, ORANGE])
ax.set_title("Class distribution (54,587 epochs)"); ax.set_ylabel("epochs")
for i, v in enumerate(counts):
    ax.text(i, v + 600, f"{100*v/sum(counts):.1f}%", ha="center", fontsize=6.5)
save(fig, "fig2_baseline")

# ---------------- Fig 3: distillation ----------------
v3 = pd.read_csv(ML / "results/results_distill/distill_folds.csv")
sub3 = pd.read_csv(ML / "results/results_distill/distill_subjects.csv")
v1_delta = np.array([0.0126, 0.0691, -0.0259, 0.0663, 0.0454])          # v1 fold-level quadratic (documented)
v2_delta = np.array([0.0126, 0.0130, 0.0016, -0.0716, -0.0166])         # v2 fold-level quadratic (documented)
v3["d_u"] = v3["kd_kappa_u"] - v3["ce_kappa_u"]
v3_fold = v3.groupby("fold").d_u.mean().reindex(range(5)).to_numpy()
sub3["d_u"] = sub3["kd_kappa_u"] - sub3["ce_kappa_u"]
subs = sub3["subject"].unique()
rng = np.random.default_rng(42)
boot = []
for _ in range(20000):
    pick = rng.choice(subs, size=len(subs), replace=True)
    boot.append(sub3[sub3.subject.isin(pick)].d_u.mean())
boot = np.array(boot); ci = np.percentile(boot, [2.5, 97.5]); d_u = sub3["d_u"].to_numpy()
fig, axs = plt.subplots(1, 2, figsize=(7.2, 2.5))
ax = axs[0]
x = np.arange(5); w = 0.27
ax.bar(x - w, v1_delta, w, color=GREY, label="v1 quad. (seed 42)")
ax.bar(x, v2_delta, w, color=ORANGE, label="v2 quad. (seed 42)")
ax.bar(x + w, v3_fold, w, color=BLUE, label="v3 unweighted (3 seeds)")
ax.axhline(0, color="black", lw=0.8)
ax.set_xticks(x); ax.set_xticklabels([f"F{i}" for i in range(5)])
ax.set_ylabel("κ(KD) − κ(CE)"); ax.set_title("Distillation effect per fold")
ax.set_ylim(-0.10, 0.16)
ax.legend(frameon=False, loc="upper center", bbox_to_anchor=(0.5, -0.32), ncol=3, fontsize=5.3)
ax = axs[1]
ax.hist(boot, bins=60, color=SKY, alpha=0.85)
ax.axvline(0, color="black", lw=1.0)
ax.axvline(d_u.mean(), color=VERM, lw=1.2, label=f"mean {d_u.mean():+.3f}")
ax.axvline(ci[0], color=GREY, ls="--", lw=0.8); ax.axvline(ci[1], color=GREY, ls="--", lw=0.8,
                                                          label=f"95% CI [{ci[0]:+.3f}, {ci[1]:+.3f}]")
ax.set_xlabel("subject-level mean Δκ unweighted (KD − CE)"); ax.set_ylabel("bootstrap count")
ax.set_title("v3 subject-level bootstrap (20 subjects, 3 seeds)")
ax.legend(frameon=False, fontsize=6)
save(fig, "fig3_distillation")

# ---------------- Fig 4: robustness ----------------
rob = pd.read_csv(ML / "results/results_robust/robustness_folds.csv")
piv = rob.groupby(["condition", "arm"])["kappa_unweighted"].mean().unstack("arm")
# v2 (mild augmentation) documented numbers; conditions it covered
v2_mild = {"clean": 0.712, "noise 0.25": 0.675, "noise 0.50": 0.336, "gain -40%": 0.528, "dropout 5%": 0.710}
conds = ["clean", "noise 0.25", "noise 0.50", "gain -40%", "dropout 5%",
         "contact loss 2s", "contact loss 5s", "gain drift", "motion 1.2Hz"]
fig, ax = plt.subplots(figsize=(7.2, 3.0))
x = np.arange(len(conds)); w = 0.27
clean = [piv.loc[c, "clean"] if c in piv.index else np.nan for c in conds]
aug3 = [piv.loc[c, "augmented"] if c in piv.index else np.nan for c in conds]
aug2 = [v2_mild.get(c, np.nan) for c in conds]
ax.bar(x - w, clean, w, color=GREY, label="clean-trained")
ax.bar(x, aug2, w, color=SKY, label="mild augmentation (v2)")
ax.bar(x + w, aug3, w, color=ORANGE, label="strong augmentation (v3)")
TH = {"clean": 0.70, "noise 0.25": 0.60, "noise 0.50": 0.40, "gain -40%": 0.55,
      "contact loss 2s": 0.55, "contact loss 5s": 0.40, "gain drift": 0.60, "motion 1.2Hz": 0.60}
for i, c in enumerate(conds):
    if c in TH:
        ax.plot([i - 1.5*w, i + 1.5*w], [TH[c], TH[c]], color="black", lw=0.9, ls=(0, (2, 1)))
ax.set_xticks(x); ax.set_xticklabels([c.replace(" ", "\n", 1) for c in conds], fontsize=6.3)
ax.set_ylabel("κ (unweighted)"); ax.set_ylim(0, 0.9)
ax.set_title("Robustness to simulated dry-electrode corruptions (dashed = pre-registered threshold)")
ax.set_ylim(0, 1.0)
ax.legend(frameon=False, ncol=3, loc="upper center", fontsize=6.2)
save(fig, "fig4_robustness")

# ---------------- Fig 5: confusion matrix (fold 4, representative) ----------------
cm = np.array([[7050,487,8,66,36],[4,142,25,7,105],[1,18,1100,170,248],[0,0,2,777,3],[0,48,58,2,576]])
labels = ["W","N1","N2","N3","REM"]
cmn = cm / cm.sum(axis=1, keepdims=True)
fig, ax = plt.subplots(figsize=(3.1, 2.7))
im = ax.imshow(cmn, cmap="Blues", vmin=0, vmax=1)
ax.set_xticks(range(5)); ax.set_xticklabels(labels); ax.set_yticks(range(5)); ax.set_yticklabels(labels)
ax.set_xlabel("predicted"); ax.set_ylabel("true")
for i in range(5):
    for j in range(5):
        ax.text(j, i, f"{100*cmn[i,j]:.0f}", ha="center", va="center", fontsize=6,
                color="white" if cmn[i,j] > 0.5 else "black")
ax.set_title("Fold 4 confusion (% of true class)", fontsize=8)
fig.colorbar(im, ax=ax, fraction=0.046, pad=0.04)
save(fig, "fig5_confusion")

print("done")
