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
the structural details from the RGB luminance image and the thermal details 
from the IR image in a single-channel (monochrome) fused output.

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

---

# Mini Report Content (New Semester: RGB–IR Ensembled Fusion, Real-Time)

## Introduction
RGB–Infrared (IR) fusion combines complementary sensing modalities to create a single informative image for downstream vision tasks. RGB images provide rich scene context such as texture, edges, and structural cues, while IR images highlight temperature-driven contrast that remains reliable under low illumination, haze, smoke, and background camouflage. For surveillance and defense-oriented perception, these complementary properties motivate fusion pipelines that can operate robustly across day/night conditions.

In this semester, the project focuses on **ensembled fusion strategies** for **RGB–IR image-based object detection** with emphasis on **real-time feasibility**. Unlike prior work where pixel-level, feature-level, and deep fusion were explored independently, this work combines **feature-guided fusion (WHAT to blend)** with **pixel-level edge-preserving fusion (HOW to blend)** to produce a stable **monochrome (grayscale) fused image** suitable for detection.

## Problem Statement
Single-modality object detection suffers from condition-specific failure modes: RGB-based detection degrades in low light, while IR-based detection may lose background context and fine structural details. A single fixed fusion method also tends to be scene-dependent, producing artifacts (halos/over-smoothing), unstable weights, or loss of target saliency. Therefore, there is a need for a **fast and reliable fusion framework** that:

- Preserves thermally salient targets (humans/vehicles) from IR.
- Preserves structural detail and edges from RGB.
- Produces a clean **grayscale fused image** with minimal artifacts.
- Supports **real-time / near real-time** operation.
- Improves or at least supports improved object detection performance compared to single-modality baselines.

## Existing System (Previous Semester Work)
The previous semester explored multiple fusion families separately:

- **Pixel-level fusion:** Direct combination rules (e.g., weighted average, simple filters). Often fast, but can introduce halos, blur, or incorrect mixing without semantic guidance.
- **Feature-level fusion:** Feature extraction (edges, keypoints, segmentation masks) to guide fusion. Produces more meaningful mixing but can lose fine detail if features are coarse.
- **Deep fusion:** Deep models learn fusion mappings; can perform well but may be computationally heavier, require larger training data, and may generalize poorly to new environments.

Limitations observed in isolated approaches typically include instability across different scenes, lack of task-driven weighting, and difficulty meeting real-time constraints with consistent quality.

## Objectives
- Develop a **two-stage feature+pixel fusion pipeline** for RGB–IR.
- Generate **attention/weight maps** to decide *what* regions should be IR-dominant vs RGB-dominant.
- Apply **edge-preserving pixel fusion (Guided Filter Fusion)** to decide *how* to blend without halos/artifacts.
- Produce a **single-channel (monochrome) fused image** suitable for detection.
- Achieve **real-time or near real-time throughput** via lightweight models, downsampling, and optimized filtering.
- Evaluate performance using:
  - Fusion quality metrics (SSIM, MI, entropy, Q^AB/F, etc.).
  - Runtime metrics (FPS/latency, CPU/GPU utilization).
  - Optional task-driven evaluation using object detection metrics (mAP/precision/recall) on fused outputs.

## Methodology (Proposed System)

### Overview
The proposed approach uses a two-stage fusion strategy:

1. **Stage 1 (Feature / “WHAT to blend”)**: derive attention maps from semantic/region cues (segmentation or saliency).
2. **Stage 2 (Pixel / “HOW to blend”)**: perform edge-preserving guided fusion using the attention maps.

The output is a **grayscale fused image**.

### Step-by-step Pipeline
1. **Input & Registration**
   - Take paired RGB and IR frames.
   - Ensure spatial alignment (same resolution and registered coordinates). Misregistration directly causes ghosting and fusion artifacts.

2. **Convert RGB to Luminance (Monochrome Path)**
   - Convert RGB to a single luminance image $Y$ (e.g., $Y=0.299R+0.587G+0.114B$).
   - Use $Y$ (not RGB color channels) for grayscale fusion.

3. **Normalization**
   - Normalize IR and luminance to a consistent range (e.g., [0, 1]) to avoid weight bias from raw intensity scaling.

4. **Stage 1: Attention Map Generation (Feature Fusion Guidance)**
   - Compute soft maps $W_{IR}(x,y)$ and $W_{RGB}(x,y)$ indicating informativeness of IR vs RGB.
   - Practical approach: run **segmentation** (or saliency) on both modalities, then convert confidence/masks into continuous weights.
   - Enforce stability constraints:
     - $W_{IR}(x,y) \in [0,1]$, $W_{RGB}(x,y) = 1 - W_{IR}(x,y)$.
     - Smooth noisy maps while preserving boundaries (edge-aware refinement).

5. **Stage 2: Guided Filter Fusion (Pixel-Level, Edge-Preserving)**
   - Fuse using the attention weights:
     $$
     F(x,y)=W_{IR}(x,y)\cdot IR(x,y)+W_{RGB}(x,y)\cdot Y(x,y)
     $$
   - Apply guided filtering (or guided refinement of weights) to avoid halos and keep boundaries sharp.

6. **Post-processing (Optional, Lightweight)**
   - Contrast normalization for visibility (e.g., mild CLAHE or gamma), keeping it stable frame-to-frame.
   - Clamp and save as grayscale.

### Why This Is an “Ensembled Fusion Strategy”
This project is “ensembled” because it combines complementary fusion principles:

- **Feature-guided mixing** (semantic/region importance) + **pixel-domain edge preservation** (artifact control).
- Optionally, multiple feature cues (segmentation, edges, keypoints) can produce multiple candidate weight maps, which can be combined (weighted average or confidence-based selection) to improve robustness across scenes.

## Proposed Tools and Techniques

### Core Software Stack
- Python (pipeline and evaluation)
- OpenCV (preprocessing, filtering, image operations)
- NumPy (fast array operations)

### Feature/Attention Map Estimation
- Lightweight segmentation/saliency model for real-time attention maps (CPU/GPU depending on availability)
- Use lower-resolution inference for speed; upsample attention maps to full resolution

### Pixel Fusion (Real-Time Friendly)
- Guided filtering / edge-aware smoothing for stable fusion
- Vectorized blending and minimized per-frame overhead

### Real-Time Optimizations
- Run segmentation at reduced scale (e.g., 320×320) and upsample weights
- Batch frames when possible (offline) or use asynchronous inference (real-time)
- Use GPU acceleration when available (CUDA)
- Consider export to ONNX for faster inference; optional TensorRT for deployment-grade speed

### Evaluation & Reporting
- Generate qualitative figures (RGB luminance vs IR vs fused) and quantitative tables (SSIM/MI/entropy/Q^AB/F)
- Add runtime reporting: per-stage timing (attention estimation, map refinement, fusion, post-process)

## Expected Outcome
- A stable **grayscale fused image** where:
  - Warm targets are strongly visible (IR contribution dominant in target regions)
  - Background and edges remain clear (RGB luminance contribution dominant in structural regions)
  - Halos and artifacts are reduced using guided filtering
- Demonstrated improvement over:
  - RGB-only and IR-only baselines under low-light / adverse conditions
  - Single-stage pixel-only fusion baseline
- Real-time feasibility:
  - A “fast mode” configuration meeting a target FPS on the available hardware
  - An “accurate mode” configuration for best fusion quality

## Conclusion
This project develops a practical two-stage RGB–IR fusion framework for object-detection-oriented perception. By combining feature-guided attention estimation (to decide *what* information matters) with guided filter fusion (to decide *how* to blend without artifacts), the method targets robust grayscale fusion across challenging conditions while maintaining real-time feasibility. The final system is evaluated using fusion metrics and runtime measurements, and it can be extended to task-driven detection evaluation to validate end performance improvements.

## References
- K. He, J. Sun, and X. Tang, “Guided Image Filtering,” in ECCV, 2010.
- Z. Wang, A. Bovik, H. Sheikh, and E. Simoncelli, “Image Quality Assessment: From Error Visibility to Structural Similarity,” IEEE TIP, 2004. (SSIM)
- C. E. Shannon, “A Mathematical Theory of Communication,” Bell System Technical Journal, 1948. (Information theory / entropy foundation)
- C. Xydeas and V. Petrovic, “Objective image fusion performance measure,” Electronics Letters, 2000. (Q^AB/F edge-based fusion metric)
- S. Hwang, J. Park, N. Kim, Y. Choi, and I. Kweon, “Multispectral Pedestrian Detection: Benchmark Dataset and Baseline,” CVPR, 2015. (RGB–thermal detection benchmark)
- R. Szeliski, “Computer Vision: Algorithms and Applications,” Springer. (Registration and vision fundamentals)
