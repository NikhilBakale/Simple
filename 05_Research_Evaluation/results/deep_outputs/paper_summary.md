---
noteId: "202569b03f3711f18ebb23e62f08eab5"
tags: []

---

# Research Evaluation Summary

## Best Result
- Method: deep, Pair: rgb3_fused, PaperScore: 0.9948, HistScore: 0.9891

## What to report in paper
- Maximize: HistCorr, HistIntersection, IR histogram faithfulness score, PaperScore.
- Minimize: Bhattacharyya distance, Chi-square distance, KS distance, CDF RMSE.
- Include both structure metrics (SSIM, QAB/F, MI) and histogram fidelity metrics.

## Method-wise mean scores
- deep: PaperScore=0.8109, HistScore=0.7978, SSIM_IR=0.8094, MI_Total=7.4335

## Notes
- This evaluation assumes grayscale comparison for fair RGB-IR-fused analysis.
- Histogram targets are computed against IR because thermal intensity preservation is the objective.