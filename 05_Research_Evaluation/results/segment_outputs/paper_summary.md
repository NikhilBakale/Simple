---
noteId: "143dc6603f3711f18ebb23e62f08eab5"
tags: []

---

# Research Evaluation Summary

## Best Result
- Method: segment, Pair: rgb1_fused_SIFT, PaperScore: 0.9862, HistScore: 0.9902

## What to report in paper
- Maximize: HistCorr, HistIntersection, IR histogram faithfulness score, PaperScore.
- Minimize: Bhattacharyya distance, Chi-square distance, KS distance, CDF RMSE.
- Include both structure metrics (SSIM, QAB/F, MI) and histogram fidelity metrics.

## Method-wise mean scores
- segment: PaperScore=0.8311, HistScore=0.8402, SSIM_IR=0.7923, MI_Total=7.6533

## Notes
- This evaluation assumes grayscale comparison for fair RGB-IR-fused analysis.
- Histogram targets are computed against IR because thermal intensity preservation is the objective.