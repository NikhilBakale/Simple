---
noteId: "1962e9e03f3711f18ebb23e62f08eab5"
tags: []

---

# Research Evaluation Summary

## Best Result
- Method: sift, Pair: rgb1_fused_SFITC, PaperScore: 0.9858, HistScore: 0.9782

## What to report in paper
- Maximize: HistCorr, HistIntersection, IR histogram faithfulness score, PaperScore.
- Minimize: Bhattacharyya distance, Chi-square distance, KS distance, CDF RMSE.
- Include both structure metrics (SSIM, QAB/F, MI) and histogram fidelity metrics.

## Method-wise mean scores
- sift: PaperScore=0.7146, HistScore=0.7664, SSIM_IR=0.6349, MI_Total=5.5425

## Notes
- This evaluation assumes grayscale comparison for fair RGB-IR-fused analysis.
- Histogram targets are computed against IR because thermal intensity preservation is the objective.