---
noteId: "6534f7b03f3611f18ebb23e62f08eab5"
tags: []

---

# Research Evaluation Summary

## Best Result
- Method: unknown, Pair: rgb1_fused, PaperScore: 0.9917, HistScore: 0.9922

## What to report in paper
- Maximize: HistCorr, HistIntersection, IR histogram faithfulness score, PaperScore.
- Minimize: Bhattacharyya distance, Chi-square distance, KS distance, CDF RMSE.
- Include both structure metrics (SSIM, QAB/F, MI) and histogram fidelity metrics.

## Method-wise mean scores
- deep: PaperScore=0.9888, HistScore=0.9864, SSIM_IR=0.9988, MI_Total=14.0738
- unknown: PaperScore=0.9888, HistScore=0.9852, SSIM_IR=0.9983, MI_Total=13.2853
- sift: PaperScore=0.9862, HistScore=0.9902, SSIM_IR=0.9981, MI_Total=13.0217

## Notes
- This evaluation assumes grayscale comparison for fair RGB-IR-fused analysis.
- Histogram targets are computed against IR because thermal intensity preservation is the objective.