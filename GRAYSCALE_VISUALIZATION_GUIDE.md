# Grayscale Fusion Visualizations Guide

## 🎨 New Visualization Types (No Bar Charts!)

For grayscale fusion evaluation, the script now generates **5 different visualization types** suitable for research papers:

---

## 📊 Generated Visualizations

### 1. **Radar/Spider Chart** 🕸️
**File:** `*_radar.png`

A circular plot showing all normalized metrics:
- SSIM Average
- MI Total
- Edge Preservation
- Entropy
- Spatial Frequency
- Fusion Balance

**Features:**
- Larger area = Better overall quality
- Color-coded quality zones (green=excellent, yellow=good)
- Grade and score displayed in title
- Easy to see strengths and weaknesses at a glance

**Use in Paper:**
```latex
\begin{figure}[h]
\centering
\includegraphics[width=0.7\textwidth]{rgb1_radar.png}
\caption{Radar chart showing normalized quality metrics for grayscale fusion.}
\label{fig:radar}
\end{figure}
```

---

### 2. **Comparison Image with Histograms** 📸
**File:** `*_comparison.png`

8-panel layout:
- **Row 1:** RGB (gray), IR (thermal colormap), Fused, Difference map
- **Row 2:** Histogram for each image

**Features:**
- Visual comparison of all inputs and output
- Histograms show intensity distribution
- Difference map highlights changes (color-coded)
- Thermal colormap for IR (better visibility)

**Use in Paper:**
```latex
\begin{figure*}[t]
\centering
\includegraphics[width=\textwidth]{rgb1_comparison.png}
\caption{Visual comparison with intensity histograms. (a) RGB source converted to grayscale, (b) IR source with thermal colormap, (c) Fused output, (d) Pixel-wise difference map.}
\label{fig:comparison}
\end{figure*}
```

---

### 3. **Line Plots with Markers** 📈
**File:** `*_lineplot.png`

4-panel line plot showing:
- **Panel 1:** SSIM progression (RGB Gray → IR → Average)
- **Panel 2:** Mutual Information (RGB → IR → Total)
- **Panel 3:** Spatial Frequency (sources vs fused)
- **Panel 4:** Overall metrics summary

**Features:**
- Large colored markers for easy reading
- Value labels on each point
- Threshold reference lines
- Shows trends and comparisons

**Use in Paper:**
```latex
\begin{figure}[h]
\centering
\includegraphics[width=\textwidth]{rgb1_lineplot.png}
\caption{Comprehensive line plot analysis of fusion quality metrics.}
\label{fig:lineplot}
\end{figure}
```

---

### 4. **Donut Charts** 🍩
**File:** `*_donut.png`

Two donut charts side-by-side:
- **Left:** Overall score composition (weighted contributions)
  - Shows how each metric contributes to final score
  - Score and grade displayed in center
  
- **Right:** Quality distribution
  - Shows how many metrics are Excellent/Good/Poor
  - Total metric count in center

**Features:**
- Percentage labels for each segment
- Color-coded by metric type
- Clean, professional look
- Great for presentations

**Use in Paper:**
```latex
\begin{figure}[h]
\centering
\includegraphics[width=\textwidth]{rgb1_donut.png}
\caption{(a) Weighted contribution of each metric to overall score. (b) Distribution of metric quality levels.}
\label{fig:donut}
\end{figure}
```

---

### 5. **Tables (LaTeX & CSV)** 📋
**Files:** `*_table.tex`, `*_table.csv`

Professional tables with all metrics organized by category.

**LaTeX Table:** Ready to copy-paste into paper
**CSV Table:** Import to Excel/Word for custom formatting

---

## 🎯 Comparison: Color vs Grayscale Visualizations

| Visualization Type | Color Fusion | Grayscale Fusion |
|-------------------|--------------|------------------|
| Bar Charts | ✅ Used | ❌ **Replaced with radar/line/donut** |
| Comparison Figure | Side-by-side images | **With histograms & difference map** |
| Metrics Chart | 4-panel bar chart | **4-panel line plot** |
| Overall Summary | Bar chart | **Radar chart** |
| Contribution | Not shown | **Donut chart** |
| Quality Distribution | Not shown | **Donut chart** |

---

## 📊 What Each Visualization Shows

### Best for Showing Overall Quality:
- ⭐ **Radar Chart** - All metrics at once in circular layout
- ⭐ **Donut Chart (left)** - Weighted contributions

### Best for Comparing Sources:
- ⭐ **Comparison Image** - Visual side-by-side
- ⭐ **Line Plot (Panel 3)** - Spatial frequency comparison

### Best for Detailed Analysis:
- ⭐ **Line Plot (4 panels)** - All metrics with thresholds
- ⭐ **Histograms** - Intensity distribution

### Best for Presentations:
- ⭐ **Radar Chart** - Clean, impressive
- ⭐ **Donut Chart** - Easy to understand

---

## 🚀 Usage

### Generate All Visualizations:
```bash
python evaluate_fusion_grayscale.py \
    --rgb rgb1.jpg \
    --ir ir1.jpg \
    --fused grayscale_fused.png
```

### Skip Visualizations (JSON only):
```bash
python evaluate_fusion_grayscale.py \
    --rgb rgb1.jpg \
    --ir ir1.jpg \
    --fused grayscale_fused.png \
    --no-visuals
```

---

## 📁 Output Structure

```
evaluation_outputs_gray/
├── image_comparison.png      ← 8-panel comparison with histograms
├── image_radar.png           ← Radar/spider chart
├── image_lineplot.png        ← 4-panel line plots
├── image_donut.png           ← Donut charts (composition + distribution)
├── image_table.tex           ← LaTeX table
└── image_table.csv           ← CSV table
```

All images are **300 DPI** and publication-ready!

---

## 💡 Tips for Research Papers

### Figures to Include:

**Minimum (3 figures):**
1. Comparison image (visual quality)
2. Radar chart (overall metrics)
3. Table (quantitative data)

**Recommended (5 figures):**
1. Comparison image
2. Radar chart
3. Line plot (detailed analysis)
4. Donut chart (composition)
5. Table

**Full (all outputs):**
- Use all 5 visualizations + table for comprehensive paper

---

## 🎨 Why These Visualizations?

### ❌ Why Not Bar Charts for Grayscale?

Bar charts are better for:
- Comparing multiple methods
- Batch comparisons
- Categorical data

For **single grayscale fusion evaluation**, alternative visualizations are better:
- **Radar charts** show multidimensional data better
- **Line plots** show progression and trends
- **Donut charts** show composition and distribution
- **More visually interesting** for papers!

### ✅ Advantages:

1. **Radar Chart:**
   - Shows all metrics simultaneously
   - Easy to spot weaknesses
   - Visually impressive
   
2. **Line Plots:**
   - Show trends and comparisons
   - Large markers = easy to read
   - Threshold lines provide context
   
3. **Donut Charts:**
   - Show composition clearly
   - Percentages visible
   - Professional appearance
   
4. **Comparison with Histograms:**
   - Visual + statistical analysis
   - Difference map highlights changes
   - All information in one figure

---

## 📝 Example Paper Structure

```latex
\section{Experimental Results}

\subsection{Visual Comparison}
Figure~\ref{fig:comparison} presents the visual comparison of the 
grayscale fusion output along with intensity histograms...

\begin{figure*}[t]
\centering
\includegraphics[width=\textwidth]{rgb1_comparison.png}
\caption{Visual comparison...}
\label{fig:comparison}
\end{figure*}

\subsection{Quantitative Evaluation}
Table~\ref{tab:metrics} summarizes the quantitative evaluation...

\input{rgb1_table.tex}

Figure~\ref{fig:radar} shows the radar chart of normalized quality 
metrics, achieving an overall score of 0.667 (Grade B)...

\begin{figure}[h]
\centering
\includegraphics[width=0.7\textwidth]{rgb1_radar.png}
\caption{Radar chart...}
\label{fig:radar}
\end{figure}

\subsection{Detailed Metric Analysis}
Figure~\ref{fig:lineplot} provides detailed analysis across all 
evaluation categories...

\begin{figure}[h]
\centering
\includegraphics[width=\textwidth]{rgb1_lineplot.png}
\caption{Line plot analysis...}
\label{fig:lineplot}
\end{figure}
```

---

## ✅ Summary

**For Grayscale Fusion:**
- ✅ Use `evaluate_fusion_grayscale.py`
- ✅ Generates 5 visualization types (NO bar charts)
- ✅ Radar, Line, Donut, Comparison, Tables
- ✅ All 300 DPI, publication-ready
- ✅ More visually interesting than bar charts!

**Perfect for research papers with grayscale fusion outputs!** 📄✨
