---
noteId: "1fe178503f3611f18ebb23e62f08eab5"
tags: []

---

# Research Evaluation for Fused Images

This folder provides a dedicated, publication-oriented evaluation pipeline for fused RGB-IR images.

## What is new here

- Explicit IR histogram-faithfulness analysis for fused outputs.
- Composite IR histogram score to support claims like "fused distribution matches thermal source".
- Paper-ready artifacts:
  - CSV (all metrics)
  - LaTeX table
  - Ranking figure
  - Per-image histogram overlays (IR vs fused)
  - Markdown summary for writing the paper

## Metrics included

Standard fusion metrics:
- SSIM (fused vs RGB gray)
- SSIM (fused vs IR)
- Mutual information (RGB and IR, plus total)
- Entropy (fused)
- Edge preservation QAB/F
- Spatial frequency, average gradient, standard deviation

IR histogram-fidelity metrics:
- Histogram correlation (higher is better)
- Histogram intersection (higher is better)
- Bhattacharyya distance (lower is better)
- Chi-square distance (lower is better)
- CDF RMSE (lower is better)
- KS distance (lower is better)
- IR histogram faithfulness composite score (higher is better)

Global score:
- PaperScore combines fusion quality and histogram faithfulness.

## Run examples

From project root:

```bash
python 05_Research_Evaluation/research_fusion_evaluation.py \
  --fused_dir 01_Edge_Feature_Fusion/outputs \
  --output_dir 05_Research_Evaluation/results/edge
```

Evaluate fused files in project root (example: rgb1_fused*.png):

```bash
python 05_Research_Evaluation/research_fusion_evaluation.py \
  --fused_dir . \
  --fused_pattern "*fused*.png" \
  --output_dir 05_Research_Evaluation/results/root_fused
```

## Output files

- research_evaluation_results.csv
- research_evaluation_table.tex
- top_ranked_results.csv
- summary_ranking.png
- paper_summary.md
- run_metadata.json
- skipped_items.json
- per_image_histograms/*_hist_overlay.png

## Paper reporting guidance

For the histogram objective (thermal-faithful fusion), report:
- High: HistCorr, HistIntersection, HistScore
- Low: Bhattacharyya, Chi-square, CDF RMSE, KS

Use PaperScore for ranking methods, but always show raw histogram distances too.

## Multi-image grayscale evaluation for all techniques

If you want many images per technique with the same histogram style panel,
grayscale fused export, and one combined table, run:

```bash
python 05_Research_Evaluation/paper_batch_grayscale_eval.py \
  --output_dir 05_Research_Evaluation/results/paper_batch_apr23 \
  --max_images_per_technique 20 \
  --save_grayscale_fused \
  --enable_object_detection
```

This produces:

- all_images_metrics.csv
- technique_mean_table.csv
- technique_mean_table.tex
- technique_summary_stats.csv
- technique_comparison.png
- histogram_panels/<technique>/*_panel.png
- grayscale_fused/<technique>/*_gray.png
- paper_batch_summary.md
- object_detection_counts.csv (if enabled)
- object_detection_summary.csv (if enabled)

### Notes on object detection counts

- The script uses a classical HOG person detector to compare trends.
- Use these counts as comparative evidence (RGB vs IR vs fused), not as final detector benchmarks.
- For final paper-level detection mAP, you can later plug in YOLO/Detr and report mAP/recall/precision.
