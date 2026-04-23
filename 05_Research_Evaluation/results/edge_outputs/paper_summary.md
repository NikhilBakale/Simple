---
noteId: "f5a0b5503f3611f18ebb23e62f08eab5"
tags: []

---

# Research Evaluation Summary

## Best Result
- Method: edge, Pair: rgb1_fused, PaperScore: 0.9917, HistScore: 0.9922

## What to report in paper
- Maximize: HistCorr, HistIntersection, IR histogram faithfulness score, PaperScore.
- Minimize: Bhattacharyya distance, Chi-square distance, KS distance, CDF RMSE.
- Include both structure metrics (SSIM, QAB/F, MI) and histogram fidelity metrics.

## Method-wise mean scores
- edge: PaperScore=0.8668, HistScore=0.8448, SSIM_IR=0.8917, MI_Total=6.8527

## Notes
- This evaluation assumes grayscale comparison for fair RGB-IR-fused analysis.
- Histogram targets are computed against IR because thermal intensity preservation is the objective.