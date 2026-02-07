# Grayscale vs Color Fusion Evaluation

## 🎨 Color Fusion (RGB Output)

Use: **`evaluate_fusion.py`**

### Metrics Used:
```
✓ SSIM (vs RGB)           - Full color comparison
✓ PSNR (vs RGB)           - Full color comparison
✓ SSIM (vs IR)            - Grayscale comparison
✓ PSNR (vs IR)            - Grayscale comparison
✓ Mutual Information      - Information from both sources
✓ Entropy                 - Information richness
✓ Edge Preservation       - Structure quality
✓ Spatial Frequency       - Detail level
✓ Overall Score           - Weighted combination
```

**Use when:** Your fusion output is RGB (colored)

---

## ⬛ Grayscale Fusion (Monochrome Output)

Use: **`evaluate_fusion_grayscale.py`**

### Key Differences:

#### ❌ **Metrics Adjusted:**

1. **SSIM (vs RGB)** → **SSIM (vs RGB Grayscale)**
   - RGB converted to grayscale first
   - Fair comparison (grayscale vs grayscale)
   
2. **PSNR (vs RGB)** → **PSNR (vs RGB Grayscale)**
   - RGB converted to grayscale first
   - Fair comparison

3. **Overall Score** → Uses **average of both SSIM values**
   - `(SSIM_RGB_Gray + SSIM_IR) / 2`
   - More balanced for grayscale output

#### ✅ **Metrics Unchanged:**

- ✓ SSIM (vs IR)
- ✓ PSNR (vs IR)
- ✓ Mutual Information
- ✓ Entropy
- ✓ Edge Preservation (Q^AB/F)
- ✓ Edge Intensity
- ✓ Spatial Frequency
- ✓ Standard Deviation
- ✓ Average Gradient
- ✓ Fusion Factor

**Use when:** Your fusion output is grayscale/monochrome

---

## 📊 Comparison Example

### Same Fusion, Different Evaluation:

**Color Evaluation (unfair for grayscale):**
```bash
python evaluate_fusion.py --rgb rgb1.jpg --ir ir1.jpg --fused gray_fused.png
```
Results:
```
SSIM (vs RGB):    0.45  ✗ Poor (comparing color to grayscale)
PSNR (vs RGB):    18.3 dB
Overall Score:    0.52 (F)  ← Unfairly low!
```

**Grayscale Evaluation (fair):**
```bash
python evaluate_fusion_grayscale.py --rgb rgb1.jpg --ir ir1.jpg --fused gray_fused.png
```
Results:
```
SSIM (vs RGB Gray): 0.82  ✓ Good (grayscale to grayscale)
SSIM (vs IR):       0.87  ✓ Good
SSIM Average:       0.845 ✓ Excellent
Overall Score:      0.78 (A)  ← Fair evaluation!
```

---

## 🎯 Which Evaluation to Use?

| Your Fusion Output | Use This Script | Why |
|-------------------|-----------------|-----|
| **RGB (Colored)** | `evaluate_fusion.py` | Full color comparison |
| **Grayscale/Monochrome** | `evaluate_fusion_grayscale.py` | Fair grayscale comparison |
| **Colored thermal overlay** | `evaluate_fusion.py` | It's still colored |
| **IR-enhanced grayscale** | `evaluate_fusion_grayscale.py` | Output is grayscale |

---

## 📝 For Your Research Paper

### If Using Grayscale Fusion:

**In your methodology section, mention:**

> "The fusion output is a grayscale image. For fair evaluation, the RGB source 
> image is converted to grayscale before computing structural similarity metrics 
> (SSIM, PSNR). Information-theoretic and edge-based metrics remain unchanged as 
> they are inherently grayscale-based."

**Table caption:**
> "Table X: Quantitative evaluation of grayscale fusion. RGB source converted to 
> grayscale for structural comparison (SSIM, PSNR). Other metrics computed directly."

**Cite this adjustment:**
- Mention that direct RGB-to-grayscale SSIM is unfair
- State that you converted RGB to grayscale first
- This is standard practice in fusion evaluation

---

## 🔬 Technical Details

### Why This Matters:

**SSIM between RGB and Grayscale:**
```python
rgb_img = [R, G, B]  # Shape: (H, W, 3)
gray_img = [Y]       # Shape: (H, W)

# Direct comparison = ERROR or unfair result
ssim(rgb_img, gray_img)  # Wrong!

# Correct approach:
rgb_gray = rgb2gray(rgb_img)  # Shape: (H, W)
ssim(rgb_gray, gray_img)      # Correct!
```

### What RGB-to-Gray Conversion Does:

Standard conversion (used by OpenCV):
```
Gray = 0.299*R + 0.587*G + 0.114*B
```

This is the **luminance channel**, which is what grayscale fusion typically represents.

---

## 📊 Expected Score Differences

Typical score changes when using correct evaluation:

| Metric | Color Eval (Wrong) | Grayscale Eval (Correct) | Difference |
|--------|-------------------|-------------------------|-----------|
| SSIM | 0.45 - 0.60 | 0.75 - 0.90 | +0.30 |
| PSNR | 15 - 20 dB | 24 - 32 dB | +10 dB |
| Overall | C or F grade | A or B grade | +2 grades |

The grayscale evaluation will give **much higher and fairer scores**.

---

## 🚀 Usage Examples

### Test Your Fusion:

```bash
# If your fusion is grayscale
python evaluate_fusion_grayscale.py \
    --rgb rgb1.jpg \
    --ir ir1.jpg \
    --fused your_gray_fusion.png \
    --output results_gray.json

# If your fusion is colored
python evaluate_fusion.py \
    --rgb rgb1.jpg \
    --ir ir1.jpg \
    --fused your_color_fusion.png \
    --output results_color.json
```

---

## ✅ Summary

**For Grayscale Fusion:**
- ✓ Use `evaluate_fusion_grayscale.py`
- ✓ RGB converted to grayscale automatically
- ✓ Fair comparison
- ✓ Higher, more accurate scores
- ✓ All other metrics still valid

**For Color Fusion:**
- ✓ Use `evaluate_fusion.py`
- ✓ Full RGB comparison
- ✓ Color preservation evaluated
- ✓ Standard evaluation

**Choose based on your fusion output format, not your input format!**
