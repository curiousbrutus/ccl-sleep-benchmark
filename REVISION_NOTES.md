# Revision notes — v0.2 (responding to external review)

Status: revision in progress. Zenodo draft 24613326 remains **unpublished**; only the author will publish.

## Accepted and fixed (external review, 29 Nov 2026)

- **Threshold count**: corrected to 5 of 9 pre-specified thresholds pass (dropout included; clean, noise 0.50, gain, motion fail). The analysis code now includes dropout in the threshold set.
- **Condition counts**: v2 = 6 conditions, v3 = 10; Table 6 now includes the 50 Hz row and labels it uninformative (identical to clean).
- **N1 caption**: corrected to "mostly REM (37%), then N2 (9%), 1% Wake"; added the Wake→N1 (6%) sentence explaining N1 precision.
- **Fold 4**: relabelled "best-performing fold"; per-class F1, confusion, ECE and QAT are explicitly fold-4-only and optimistic.
- **Labels**: Sleep-EDF is R&K-scored; text now says so, cites Rechtschaffen & Kales (1968), and maps S3+S4→N3.
- **AdamW citation**: replaced Kingma & Ba with Loshchilov & Hutter (2019).
- **HOPE / Flow sentences**: removed (off-topic; the HOPE citation did not support the claim).
- **SleepFM**: corrected to ~585k hours / ~65k participants.
- **Lanthier**: kept κ = 0.76 and 84% usable nights; removed the unverified "15-min N3 bias".
- **Motion**: no longer called the limiting corruption. The clean model passes the 0.60 threshold; strong augmentation lowers motion most. IMU gating is stated as a hypothesis.
- **Strong augmentation clean drop**: marked suggestive and within run-to-run variance.
- **"Bigger teacher"**: reworded to "two-channel teacher"; teacher is 4,805 vs 4,789 params.
- **Distillation**: v1/v2 quadratic null shown; v3 unweighted +0.045 (CI [0.020, 0.069]) vs quadratic +0.005 (p=0.63); v1 logged quadratic only; fold-level t/permutation shown; "half training cost" removed; teacher-channel interpretation marked as interpretation. The result is explicitly metric-dependent and the v3 selection change is flagged as a confound pending the control run.
- **Pre-registration**: replaced with "pre-specified"; no external registry claimed.
- **Weighted κ framing**: unweighted κ is now primary; quadratic is secondary.
- **Wake trimming**: stated explicitly (none); class imbalance and comparability implications added.
- **Fold appendix**: deterministic assignment added (Appendix A) with per-subject fold-4 κ.
- **Preprocessing**: native 100 Hz, 0.5–30 Hz band-pass, no notch stage.
- **ECE/QAT scope**: fold-4, FP32; serialized-size explanation (4.8 KB weights vs 15 KB state).
- **Baseline depth**: majority-class reference added; EEGNet justification and epoch-independence noted.
- **Early stopping**: quadratic-κ training signal acknowledged as a limitation; test metrics remain unweighted primary.
- **Title/abstract**: "Benchmark" → "Baseline"; "release" → "will release"; "largest application" softened; device-pilot paragraph removed; product language removed.
- **Context**: added Muse-S κ 0.76 / 84% usable and DistillSleep macro-F1 0.78–0.81, with an explicit non-comparability warning.
- **Continual learning**: added to future work as a separate, pre-specified study; not claimed.

## Pending

- Distillation v3 (seeds 42/43/44, unweighted, subject-level) completed: KD beats CE on unweighted κ (+0.045, 95% CI [0.020, 0.069], 15/20 subjects), but not on quadratic-weighted κ (+0.005, p=0.63). The paper now reports a metric-dependent result, not a null; title changed to "Metric-Dependent Distillation".
- Quadratic-selection control completed (seed 42, both metrics): unweighted KD−CE = +0.055 (95% CI [0.008, 0.102], 13/20; fold-level +0.058, p=0.10), quadratic +0.019 (p=0.38, 9/20). The unweighted benefit does not depend on selecting on unweighted κ; the evaluation metric is the deciding factor. Added to Table 5 and the text.
- Optional v1.1 reruns: QAT on all five folds; pooled confusion/per-class over all folds; trimmed-wake variant; baseline multi-seed.
