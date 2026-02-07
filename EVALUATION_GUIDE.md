# Evaluation Guide - Research Paper Outputs

This guide explains how to generate publication-ready outputs (tables, graphs, figures) from the fusion evaluation script.

## 📊 Available Output Formats

The evaluation script now generates multiple output formats suitable for research papers:

### 1. **Comparison Figures** (PNG, 300 DPI)
- Side-by-side visualization of RGB, IR, and Fused images
- Perfect for visual comparison in papers
- High-resolution (300 DPI) for publication quality

### 2. **Metrics Charts** (PNG, 300 DPI)
- 4-panel bar chart showing all evaluation metrics
- Includes structural quality, information theory, edge preservation, and overall assessment
- Color-coded for easy interpretation

### 3. **LaTeX Tables** (.tex files)
- Ready-to-use LaTeX table code
- Properly formatted with `\multirow` for grouped metrics
- Just copy-paste into your LaTeX document

### 4. **CSV Tables** (.csv files)
- Import into Excel, Google Sheets, or any spreadsheet software
- Easy to format as needed for your paper

### 5. **Batch Comparison Charts** (PNG, 300 DPI)
- Bar charts comparing multiple images across all metrics
- Heatmap visualization of all metrics
- Statistical summary with averages

---

## 🚀 Usage Examples

### Single Image Evaluation (with all outputs)

```bash
python evaluate_fusion.py \
    --rgb path/to/rgb_image.jpg \
    --ir path/to/ir_image.jpg \
    --fused path/to/fused_image.jpg
```

**Generated Files:**
```
path/to/evaluation_outputs/
├── rgb_image_comparison.png       # Side-by-side figure
├── rgb_image_metrics.png          # Metrics bar chart
├── rgb_image_table.tex            # LaTeX table
├── rgb_image_table.csv            # CSV table
└── rgb_image_evaluation.json      # Raw data
```

### Batch Evaluation (compare multiple fusion results)

```bash
python evaluate_fusion.py \
    --rgb_dir path/to/rgb_images/ \
    --ir_dir path/to/ir_images/ \
    --fused_dir path/to/fused_images/ \
    --output_dir evaluation_results
```

**Generated Files:**
```
evaluation_results/
├── batch_comparison_charts.png    # Multi-image comparison
├── metrics_heatmap.png           # Heatmap of all metrics
├── batch_summary_table.csv       # Summary CSV table
├── batch_results_table.tex       # LaTeX table with all results
├── evaluation_summary.json       # Complete results JSON
└── [individual image outputs...]  # Per-image files
```

### Skip Visual Outputs (JSON only)

```bash
python evaluate_fusion.py \
    --rgb rgb.jpg \
    --ir ir.jpg \
    --fused fused.jpg \
    --no-visuals
```

---

## 📋 Output Details

### 1. Comparison Figure
**File:** `*_comparison.png`

A 3-panel figure showing:
- Left: RGB source image
- Center: IR source image  
- Right: Fused output with quality score

**Usage in Paper:**
```latex
\begin{figure}[h]
\centering
\includegraphics[width=\textwidth]{rgb1_comparison.png}
\caption{RGB-IR fusion comparison. (a) RGB source image, (b) IR source image, (c) Fused output (Overall Score: 0.823).}
\label{fig:fusion_comparison}
\end{figure}
```

---

### 2. Metrics Chart
**File:** `*_metrics.png`

A 4-panel chart showing:
- **Panel 1:** Structural quality (SSIM, PSNR)
- **Panel 2:** Information theory (MI, Entropy)
- **Panel 3:** Edge preservation (Q^AB/F, Edge Intensity, Spatial Freq)
- **Panel 4:** Overall assessment (Overall Score, Fusion Balance)

**Usage in Paper:**
```latex
\begin{figure}[h]
\centering
\includegraphics[width=\textwidth]{rgb1_metrics.png}
\caption{Quantitative evaluation metrics for the proposed fusion method.}
\label{fig:metrics}
\end{figure}
```

---

### 3. LaTeX Table
**File:** `*_table.tex`

A professionally formatted LaTeX table with all metrics grouped by category.

**Usage in Paper:**
Simply copy the contents of the `.tex` file into your LaTeX document:
```latex
\input{rgb1_table.tex}
```

Or copy-paste the entire table code directly.

**Example Output:**
| Metric Category | Metric | Value |
|----------------|---------|--------|
| Structural Quality | SSIM | 0.8234 |
| | PSNR (RGB) | 28.45 dB |
| | PSNR (IR) | 31.22 dB |
| Information Theory | MI (RGB) | 1.234 |
| ... | ... | ... |

---

### 4. CSV Table
**File:** `*_table.csv`

Spreadsheet-compatible format with three columns:
- Metric Category
- Metric
- Value

**Usage:**
1. Open in Excel/Google Sheets
2. Format as needed (borders, colors, fonts)
3. Export as image or copy to Word document

---

### 5. Batch Comparison Charts
**File:** `batch_comparison_charts.png`

Four bar charts comparing all images:
- SSIM comparison with threshold line
- MI Total comparison
- Edge preservation (Q^AB/F)
- Overall quality scores with grade thresholds

**Usage in Paper:**
```latex
\begin{figure}[h]
\centering
\includegraphics[width=\textwidth]{batch_comparison_charts.png}
\caption{Comparative analysis of fusion quality across test dataset. Green bars indicate excellent performance, yellow indicates acceptable, and red indicates poor performance.}
\label{fig:batch_comparison}
\end{figure}
```

---

### 6. Metrics Heatmap
**File:** `metrics_heatmap.png`

A color-coded heatmap showing all metrics for all images:
- Rows: Different metrics (SSIM, MI Total, Q^AB/F, etc.)
- Columns: Different images
- Colors: Green (high) to Red (low)

**Usage in Paper:**
```latex
\begin{figure}[h]
\centering
\includegraphics[width=\textwidth]{metrics_heatmap.png}
\caption{Comprehensive heatmap visualization of all evaluation metrics across the test dataset. Warmer colors indicate better performance.}
\label{fig:heatmap}
\end{figure}
```

---

### 7. Batch Summary CSV
**File:** `batch_summary_table.csv`

A comprehensive table with columns:
- Image name
- SSIM
- MI Total
- Q^AB/F
- Entropy
- Spatial Frequency
- Overall Score

Perfect for creating custom tables in your paper.

---

### 8. Batch LaTeX Table
**File:** `batch_results_table.tex`

A wide LaTeX table showing all images and their metrics, including:
- Individual results for each image
- **Average row** at the bottom with mean values

**Usage in Paper:**
```latex
\input{batch_results_table.tex}
```

---

## 📊 Understanding the Metrics

### Structural Quality
- **SSIM (0-1):** Structural similarity. Higher is better. >0.7 = Good, >0.9 = Excellent
- **PSNR (dB):** Peak signal-to-noise ratio. Higher is better. >25 dB = Good

### Information Theory
- **MI (Mutual Information):** Information preserved from source. Higher is better. >2.0 = Good
- **Entropy:** Information richness. Higher is better. Max ≈ 8.0 for 8-bit images

### Edge Preservation
- **Q^AB/F (0-1):** Edge preservation quality. Higher is better. >0.6 = Good, >0.8 = Excellent
- **Edge Intensity:** Average edge strength. Compare fused vs sources
- **Spatial Frequency:** High-frequency content. Higher usually indicates more detail

### Visual Quality
- **Standard Deviation:** Contrast measure. Higher = more contrast
- **Average Gradient:** Edge sharpness. Higher = sharper edges

### Fusion Specific
- **Fusion Factor (0-1):** Balance between RGB and IR. 0 = perfectly balanced, 1 = unbalanced
- **Overall Score (0-1):** Weighted combination of all metrics

### Quality Grades
- **A+ (≥0.85):** Excellent fusion quality
- **A (≥0.75):** Very good fusion quality
- **B (≥0.65):** Good fusion quality
- **C (≥0.55):** Acceptable fusion quality
- **F (<0.55):** Poor fusion quality

---

## 💡 Tips for Research Papers

### 1. **Use High-Resolution Figures**
All images are generated at 300 DPI, which is publication quality. No need to upscale.

### 2. **Cite Metrics Properly**
When referencing metrics in your paper:
- SSIM: Wang et al., "Image Quality Assessment: From Error Visibility to Structural Similarity," IEEE TIP, 2004
- Q^AB/F: Xydeas & Petrovic, "Objective Image Fusion Performance Measure," Electronics Letters, 2000
- MI: Mutual Information - standard information theory metric

### 3. **Compare with Baselines**
Run evaluation on:
- Your proposed method
- Baseline methods (average fusion, PCA, etc.)
- State-of-the-art methods

Then use the batch comparison charts to show superiority.

### 4. **Statistical Significance**
The batch evaluation provides means. Consider adding:
- Standard deviations
- Statistical tests (t-test, ANOVA)
- Confidence intervals

### 5. **Visual + Quantitative**
Combine both in your paper:
- Use comparison figures for visual quality
- Use metrics charts/tables for quantitative proof
- Use heatmaps for comprehensive overview

---

## 🔬 Example Paper Structure

### Experimental Results Section
```latex
\section{Experimental Results}

\subsection{Qualitative Evaluation}
Figure~\ref{fig:fusion_comparison} shows the visual comparison of our 
proposed fusion method...

\subsection{Quantitative Evaluation}
Table~\ref{tab:fusion_metrics} presents the comprehensive quantitative 
evaluation using standard fusion metrics...

\subsection{Comparative Analysis}
We compared our method against state-of-the-art approaches on a test 
dataset of 10 RGB-IR image pairs. As shown in Figure~\ref{fig:batch_comparison}, 
our method achieves superior performance...

The heatmap in Figure~\ref{fig:heatmap} provides a comprehensive 
overview of performance across all metrics and test images...
```

---

## 🎯 Quick Start Example

Let's say you have fusion results from different methods:

```bash
# Method 1: Edge-based fusion
python evaluate_fusion.py \
    --rgb_dir test_images/rgb/ \
    --ir_dir test_images/ir/ \
    --fused_dir results/edge_fusion/ \
    --output_dir evaluation/edge_method

# Method 2: Deep learning fusion  
python evaluate_fusion.py \
    --rgb_dir test_images/rgb/ \
    --ir_dir test_images/ir/ \
    --fused_dir results/deep_fusion/ \
    --output_dir evaluation/deep_method

# Method 3: Your proposed method
python evaluate_fusion.py \
    --rgb_dir test_images/rgb/ \
    --ir_dir test_images/ir/ \
    --fused_dir results/proposed_method/ \
    --output_dir evaluation/proposed_method
```

Now you have three sets of outputs to compare in your paper!

---

## 📝 Common Issues

### Issue: "No module named 'matplotlib'"
**Solution:** Install visualization dependencies:
```bash
pip install matplotlib seaborn pandas scikit-image
```

Or update requirements:
```bash
pip install -r requirements.txt
```

### Issue: Images look too small in paper
**Solution:** All images are 300 DPI. Adjust figure width in LaTeX:
```latex
\includegraphics[width=0.8\textwidth]{figure.png}
```

### Issue: LaTeX table too wide
**Solution:** The batch table uses `\resizebox`. If still too wide, use landscape:
```latex
\begin{landscape}
\input{batch_results_table.tex}
\end{landscape}
```

---

## 📚 Additional Resources

- **LaTeX Table Generator:** https://www.tablesgenerator.com/
- **Color Schemes:** Generated charts use colorblind-friendly colors
- **Figure Guidelines:** Most journals require 300 DPI for figures ✓

---

## ✅ Checklist for Paper Submission

Before submitting your paper, make sure you have:

- [ ] Comparison figures for representative examples
- [ ] Metrics charts showing quantitative results  
- [ ] Tables with numerical values (LaTeX or formatted)
- [ ] Batch comparison showing superiority over baselines
- [ ] Heatmap for comprehensive overview (optional but impressive)
- [ ] Statistical analysis (means, std dev)
- [ ] Proper citations for all metrics used

---

**Happy Publishing! 📄✨**
