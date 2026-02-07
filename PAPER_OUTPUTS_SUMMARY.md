# Research Paper Outputs - Quick Reference

## ✅ What You Can Now Generate

The enhanced evaluation script generates **publication-ready outputs** in multiple formats:

---

## 📊 Visual Outputs (PNG, 300 DPI)

### 1. **Side-by-Side Comparison Figure**
```
[RGB Image] | [IR Image] | [Fused Image (Score: 0.823)]
```
- Perfect for showing visual quality
- Use as Figure 1 in your paper
- Shows all three images side-by-side

**LaTeX Usage:**
```latex
\begin{figure}[h]
\centering
\includegraphics[width=\textwidth]{rgb1_comparison.png}
\caption{RGB-IR fusion comparison.}
\label{fig:comparison}
\end{figure}
```

---

### 2. **Metrics Bar Chart (4 Panels)**
```
[Structural Quality] | [Information Theory]
[Edge Preservation]  | [Overall Assessment]
```
- Shows all quantitative metrics visually
- Color-coded bars with values
- Use as Figure 2 in your paper

**LaTeX Usage:**
```latex
\begin{figure}[h]
\centering
\includegraphics[width=\textwidth]{rgb1_metrics.png}
\caption{Quantitative evaluation metrics.}
\label{fig:metrics}
\end{figure}
```

---

### 3. **Batch Comparison Charts (4 Panels)**
```
[SSIM Comparison]     | [MI Comparison]
[Edge Preservation]   | [Overall Scores]
```
- Compares multiple images
- Shows which images perform best
- Color-coded by quality (green=good, red=poor)
- Includes threshold lines

**Use Case:** "As shown in Figure 3, our method achieves superior performance across all test images..."

---

### 4. **Comprehensive Heatmap**
```
                  Image1  Image2  Image3 ...
SSIM              █████   ████    █████
MI Total          ████    █████   ████
Q^AB/F            █████   ████    █████
Entropy           ████    ████    █████
Spatial Freq      █████   █████   ████
Overall Score     █████   ████    █████
```
- Color gradient: Green (high) → Red (low)
- Shows all metrics for all images
- Great for comprehensive overview

**Use Case:** "The heatmap in Figure 4 provides a comprehensive overview of performance..."

---

## 📋 Table Outputs

### 5. **LaTeX Table** (.tex file)

Ready-to-use LaTeX code:

```latex
\begin{table}[h]
\centering
\caption{Quantitative Evaluation of RGB-IR Fusion Quality}
\label{tab:fusion_metrics}
\begin{tabular}{|l|c|c|}
\hline
\textbf{Metric Category} & \textbf{Metric} & \textbf{Value} \\
\hline
\hline
\multirow{3}{*}{Structural Quality} & SSIM & 0.8234 \\
                                     & PSNR (RGB) & 28.45 dB \\
                                     & PSNR (IR) & 31.22 dB \\
\hline
... (more rows) ...
\end{tabular}
\end{table}
```

**Just copy-paste into your LaTeX paper!**

---

### 6. **CSV Table** (.csv file)

Import to Excel, Google Sheets, or Word:

| Metric Category | Metric | Value |
|----------------|---------|--------|
| Structural Quality | SSIM | 0.8234 |
| Structural Quality | PSNR (RGB) | 28.45 dB |
| Structural Quality | PSNR (IR) | 31.22 dB |
| Information Theory | MI (RGB) | 1.234 |
| Information Theory | MI (IR) | 1.456 |
| ... | ... | ... |

Format in Excel, then copy to Word or export as image.

---

### 7. **Batch Summary Table** (.csv file)

Compare multiple fusion results:

| Image | SSIM | MI Total | Q^AB/F | Entropy | Spatial Freq | Overall Score |
|-------|------|----------|--------|---------|--------------|---------------|
| rgb1 | 0.823 | 2.456 | 0.745 | 7.234 | 45.23 | 0.756 |
| rgb2 | 0.867 | 2.678 | 0.812 | 7.456 | 48.45 | 0.823 |
| rgb3 | 0.789 | 2.234 | 0.689 | 7.123 | 42.34 | 0.712 |
| **Avg** | **0.826** | **2.456** | **0.749** | **7.271** | **45.34** | **0.764** |

---

### 8. **Batch LaTeX Table** (.tex file)

All results in one table with averages:

```latex
\begin{table}[h]
\centering
\caption{Batch Evaluation Results: RGB-IR Fusion Quality Metrics}
\label{tab:batch_results}
\resizebox{\textwidth}{!}{%
\begin{tabular}{|l|c|c|c|c|c|c|}
\hline
\textbf{Image} & \textbf{SSIM} & \textbf{MI} & ... \\
\hline
rgb1 & 0.8234 & 2.456 & ... \\
rgb2 & 0.8567 & 2.678 & ... \\
\hline
\textbf{Average} & \textbf{0.826} & \textbf{2.456} & ... \\
\hline
\end{tabular}%
}
\end{table}
```

---

## 📊 Data Output

### 9. **JSON Files**

Raw data for custom analysis:

```json
{
  "SSIM": 0.8234,
  "PSNR_RGB": 28.45,
  "PSNR_IR": 31.22,
  "MI_RGB": 1.234,
  "MI_IR": 1.456,
  "MI_Total": 2.690,
  "Entropy_Fused": 7.234,
  "Edge_Preservation_QAB": 0.745,
  "Edge_Intensity_Fused": 45.23,
  "Spatial_Freq_Fused": 48.45,
  "Std_Dev_Fused": 56.78,
  "Avg_Gradient_Fused": 12.34,
  "Fusion_Factor": 0.123,
  "Overall_Score": 0.756,
  "metadata": {
    "rgb_path": "...",
    "ir_path": "...",
    "fused_path": "...",
    "timestamp": "2026-01-22T...",
    "image_size": "640x480"
  }
}
```

---

## 🚀 How to Use

### Single Image:
```bash
python evaluate_fusion.py \
    --rgb rgb_image.jpg \
    --ir ir_image.jpg \
    --fused fused_image.jpg
```

**Output:** 4 figures + 2 tables + 1 JSON = 7 files

---

### Batch (Multiple Images):
```bash
python evaluate_fusion.py \
    --rgb_dir rgb_images/ \
    --ir_dir ir_images/ \
    --fused_dir fused_images/ \
    --output_dir evaluation_results
```

**Output:** All single outputs + 4 batch comparisons = Complete evaluation package

---

## 📝 Example Paper Structure

```latex
\section{Experimental Results}

\subsection{Qualitative Analysis}
Figure~\ref{fig:comparison} shows the visual comparison of our proposed 
fusion method. As can be seen, the fused image successfully preserves 
both the color information from the RGB image and the thermal details 
from the IR image.

\begin{figure}[h]
\centering
\includegraphics[width=\textwidth]{rgb1_comparison.png}
\caption{RGB-IR fusion comparison. Left: RGB source, Center: IR source, 
Right: Fused output (Overall Score: 0.823).}
\label{fig:comparison}
\end{figure}

\subsection{Quantitative Evaluation}
Table~\ref{tab:metrics} presents the comprehensive quantitative evaluation 
using standard fusion metrics. Our method achieves an SSIM of 0.823, 
indicating excellent structural preservation...

\input{rgb1_table.tex}

Figure~\ref{fig:metrics} shows the detailed breakdown of all evaluation 
metrics across four categories...

\begin{figure}[h]
\centering
\includegraphics[width=\textwidth]{rgb1_metrics.png}
\caption{Quantitative evaluation metrics for the proposed fusion method.}
\label{fig:metrics}
\end{figure}

\subsection{Comparative Analysis}
We evaluated our method on a test dataset of 10 RGB-IR image pairs. 
Figure~\ref{fig:batch} shows the comparative analysis across all test images...

\begin{figure}[h]
\centering
\includegraphics[width=\textwidth]{batch_comparison_charts.png}
\caption{Comparative analysis across test dataset. Our method consistently 
achieves high scores (green bars) across all metrics.}
\label{fig:batch}
\end{figure}

The comprehensive heatmap in Figure~\ref{fig:heatmap} provides an overview 
of performance across all metrics and test images...

\begin{figure}[h]
\centering
\includegraphics[width=\textwidth]{metrics_heatmap.png}
\caption{Comprehensive heatmap visualization of all evaluation metrics.}
\label{fig:heatmap}
\end{figure}

Table~\ref{tab:batch} summarizes the results for all test images, with 
average scores provided in the bottom row...

\input{batch_results_table.tex}
```

---

## ✅ Checklist for Your Paper

Before submission, make sure you have:

- [ ] **Figures (4):**
  - [ ] Comparison figure showing visual quality
  - [ ] Metrics chart showing quantitative results
  - [ ] Batch comparison showing multi-image performance
  - [ ] Heatmap showing comprehensive overview

- [ ] **Tables (2):**
  - [ ] Single image metrics table
  - [ ] Batch results comparison table

- [ ] **Analysis:**
  - [ ] Discussion of visual quality (use comparison figure)
  - [ ] Discussion of quantitative metrics (use tables)
  - [ ] Comparison with baselines (use batch charts)
  - [ ] Statistical significance (means, std dev)

- [ ] **Citations:**
  - [ ] SSIM metric citation
  - [ ] Q^AB/F metric citation
  - [ ] Mutual Information reference

---

## 📚 Metric Interpretation

| Metric | Range | Good Value | Excellent Value |
|--------|-------|------------|-----------------|
| SSIM | 0-1 | >0.7 | >0.9 |
| PSNR | dB | >25 | >30 |
| MI Total | 0-∞ | >2.0 | >3.0 |
| Q^AB/F | 0-1 | >0.6 | >0.8 |
| Entropy | 0-8 | >6.5 | >7.5 |
| Overall Score | 0-1 | >0.65 (B) | >0.85 (A+) |

---

## 🎯 Quick Tips

1. **All figures are 300 DPI** - No need to upscale
2. **LaTeX tables are ready** - Just copy-paste
3. **CSV tables** - Open in Excel, format, export
4. **Batch evaluation** - Compare your method with baselines
5. **Heatmaps** - Great for showing comprehensive performance
6. **Color coding** - Green=Good, Yellow=Acceptable, Red=Poor

---

**You now have everything needed for publication! 🎉📄**

See [EVALUATION_GUIDE.md](EVALUATION_GUIDE.md) for detailed documentation.
