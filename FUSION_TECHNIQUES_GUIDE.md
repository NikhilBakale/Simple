# RGB-IR Image Fusion Techniques - Complete Guide

## Overview

This document describes four complementary fusion techniques for combining RGB (visible light) and IR (infrared) images. Each technique operates on different image features and is suitable for different scenarios.

---

## Technique 1: Edge-Based Feature Fusion

### How It Works

Edge-based fusion extracts edge features from both RGB and IR images using three complementary edge detectors, then combines them based on edge strength and density.

**Algorithm Steps:**

1. **Edge Detection**: Apply three edge detectors to both images
   - **Sobel**: Detects gradients in X and Y directions
   - **Canny**: Detects edges with hysteresis thresholding
   - **Laplacian**: Detects edges based on second derivative

2. **Edge Strength Computation**: Calculate edge magnitude for each pixel

3. **Density Map Creation**: Compute local edge density using Gaussian weighting

4. **Fusion Weight Calculation**: Determine pixel-wise weights based on edge strength

5. **Image Fusion**: Blend RGB and IR using computed weights

### Mathematical Rules

#### Edge Detection Formulas

**Sobel Edge Detection:**
```
Gx = [-1  0  1]     Gy = [-1 -2 -1]
     [-2  0  2]          [ 0  0  0]
     [-1  0  1]          [ 1  2  1]

Edge_magnitude = sqrt(Gx² + Gy²)
```

**Laplacian Edge Detection:**
```
Laplacian = [0  1  0]
            [1 -4  1]
            [0  1  0]
```

**Canny Edge Detection:**
```
1. Gaussian smoothing: G(x,y) = (1/2πσ²) * e^(-(x²+y²)/2σ²)
2. Gradient computation using Sobel
3. Non-maximum suppression
4. Hysteresis thresholding: T_low < edge < T_high
```

#### Edge Strength Combination

```
Edge_RGB(x,y) = w1*Sobel_RGB + w2*Canny_RGB + w3*Laplacian_RGB
Edge_IR(x,y) = w1*Sobel_IR + w2*Canny_IR + w3*Laplacian_IR

where w1 = 0.4, w2 = 0.4, w3 = 0.2 (weights for each detector)
```

#### Density Map Creation

```
Density(x,y) = Σ Edge(xi,yi) * G(distance(x,y), sigma)

where G(d, σ) = e^(-d²/2σ²) (Gaussian kernel)
```

#### Fusion Weight Calculation

```
Total_Edge(x,y) = Edge_RGB(x,y) + Edge_IR(x,y) + ε

Weight_IR(x,y) = Edge_IR(x,y) / Total_Edge(x,y)
Weight_RGB(x,y) = 1 - Weight_IR(x,y)

where ε = 1e-6 (prevents division by zero)
```

#### Final Fusion Formula

```
Fused(x,y) = Weight_RGB(x,y) * RGB(x,y) + Weight_IR(x,y) * IR_3ch(x,y)

where IR_3ch = grayscale IR converted to 3 channels
```

### Output Rules

1. **Edge Preservation**: Strong edges from either image are preserved
2. **Adaptive Weighting**: Regions with stronger edges get higher contribution
3. **Smooth Transitions**: Gaussian smoothing ensures no abrupt changes
4. **Color Preservation**: RGB color information maintained in low-edge regions

### When to Use

- ✅ Scenes with strong edges and boundaries
- ✅ Object detection and recognition tasks
- ✅ When edge information is critical
- ✅ Fast processing needed (fastest method)

---

## Technique 2: Segmentation-Based Feature Fusion

### How It Works

Segmentation-based fusion uses deep learning models to segment images into semantic regions (objects, background), then fuses based on regional importance and saliency.

**Algorithm Steps:**

1. **Semantic Segmentation**: Extract object masks using deep learning
   - **YOLOv8**: Fast, accurate object detection/segmentation
   - **DeepLabV3**: Dense semantic segmentation
   - **FCN**: Fully Convolutional Networks

2. **Saliency Detection**: Identify important regions in IR image

3. **Region Weight Computation**: Calculate importance per region

4. **Guided Fusion**: Blend based on semantic and saliency information

5. **Post-Processing**: Enhance details and contrast

### Mathematical Rules

#### Semantic Segmentation

**YOLOv8 Output:**
```
Mask(x,y) = {
    1  if pixel belongs to detected object
    0  otherwise
}

Confidence(x,y) = probability that pixel belongs to object class
```

**DeepLabV3 Output:**
```
Segmentation_map(x,y) = argmax_c P(class_c | x,y)

where c ∈ {background, person, vehicle, ...} (21 COCO classes)
```

#### IR Saliency Map

```
Saliency_IR(x,y) = Adaptive_Threshold(IR, blockSize=21, C=10)

where:
- Threshold(x,y) = Mean(neighborhood) - C
- Binary output: 1 for salient, 0 for non-salient
```

#### Weight Computation

**RGB Weight:**
```
Weight_RGB(x,y) = Mask_RGB(x,y) * (1 - α) + (1 - Mask_RGB(x,y)) * β

where α = 0.7 (object region emphasis)
      β = 0.5 (background weight)
```

**IR Weight:**
```
Weight_IR(x,y) = Saliency_IR(x,y) * Mask_IR(x,y) * γ

where γ = 0.6 (IR contribution factor)
```

**Normalized Weights:**
```
Total_weight(x,y) = Weight_RGB(x,y) + Weight_IR(x,y) + ε

W_RGB_norm(x,y) = Weight_RGB(x,y) / Total_weight(x,y)
W_IR_norm(x,y) = Weight_IR(x,y) / Total_weight(x,y)
```

#### Fusion Formula

```
Fused(x,y) = W_RGB_norm * RGB(x,y) + W_IR_norm * IR_enhanced(x,y)

where IR_enhanced = CLAHE(IR) (Contrast Limited Adaptive Histogram Equalization)
```

#### Detail Enhancement

```
Detail_IR(x,y) = IR(x,y) - GaussianBlur(IR, σ=2.0)

Fused_final(x,y) = Fused(x,y) + λ * Detail_IR(x,y) * W_IR_norm(x,y)

where λ = 0.4 (detail enhancement factor)
```

### Output Rules

1. **Object Priority**: Detected objects get higher weight from source with better visibility
2. **Semantic Awareness**: Different fusion weights for different object classes
3. **Saliency-Guided**: IR thermal signatures guide fusion in important regions
4. **Detail Preservation**: High-frequency details from IR added to RGB base

### When to Use

- ✅ Object detection and tracking scenarios
- ✅ Scenes with clear object-background separation
- ✅ When semantic understanding is important
- ✅ Surveillance and monitoring applications
- ✅ GPU available (YOLOv8: 0.77s, DeepLabV3: 9.8s on RTX 4050)

---

## Technique 3: SIFT Feature-Based Fusion

### How It Works

SIFT (Scale-Invariant Feature Transform) fusion detects keypoints in both images, matches them, and creates density maps to guide fusion. Supports multiple detectors (SIFT, ORB, AKAZE, BRISK).

**Algorithm Steps:**

1. **Feature Detection**: Detect keypoints using selected detector
   - **SIFT**: Scale-invariant, rotation-invariant (best quality)
   - **ORB**: Fast binary descriptor (oriented FAST)
   - **AKAZE**: Accelerated KAZE (fastest, good quality)
   - **BRISK**: Binary Robust Invariant Scalable Keypoints

2. **Feature Matching**: Match keypoints between RGB and IR using FLANN/BFMatcher

3. **RANSAC Filtering**: Remove outlier matches using homography estimation

4. **Density Map Creation**: Generate feature density maps with Gaussian weighting

5. **Multi-Scale Analysis**: Combine density with gradient information

6. **Weighted Fusion**: Blend based on feature density and importance

### Mathematical Rules

#### SIFT Feature Detection

**Scale-Space Representation:**
```
L(x, y, σ) = G(x, y, σ) * I(x, y)

where G(x,y,σ) = (1/2πσ²) * e^(-(x²+y²)/2σ²)
```

**Difference of Gaussian (DoG):**
```
D(x, y, σ) = L(x, y, kσ) - L(x, y, σ)

Keypoint at (x,y,σ) if D(x,y,σ) is local extremum
```

**Keypoint Descriptor (128-dimensional):**
```
Descriptor = [h1, h2, ..., h128]

where hi = histogram of gradient orientations in 4×4 subregion
```

#### Feature Matching

**Lowe's Ratio Test:**
```
Match accepted if: distance(match1) < ratio * distance(match2)

where ratio = 0.75 (default)
      match1 = closest neighbor
      match2 = second closest neighbor
```

**Distance Threshold:**
```
Valid match if: distance(match) < threshold

where threshold = 200 for SIFT (L2 distance)
                = 100 for ORB/AKAZE/BRISK (Hamming distance)
```

#### RANSAC Homography Filtering

```
H = [h11 h12 h13]
    [h21 h22 h23]
    [h31 h32 h33]

x'_i = H * x_i

Inlier if: ||x'_i - x_i|| < ransac_threshold (default: 5.0 pixels)
```

#### Density Map Creation

**Point-Based Density:**
```
Density(x,y) = Σ_i weight_i * δ(x-xi, y-yi)

where weight_i = keypoint_response_i * (1 + size_i/100)
      δ = Dirac delta function (point contribution)
```

**Gaussian Smoothing:**
```
Density_smooth(x,y) = G(x,y,σ) * Density(x,y)

where σ = gaussian_sigma * 0.7 (adaptive smoothing)
```

**Normalization:**
```
Density_norm(x,y) = Density_smooth(x,y) / Percentile_99(Density_smooth)

Clamped to [0, 1]
```

#### Multi-Scale Weight Computation

**Gradient Magnitude:**
```
Grad_x = Sobel_x(Image)
Grad_y = Sobel_y(Image)

Gradient(x,y) = sqrt(Grad_x² + Grad_y²)

Normalized: Grad_norm = Gradient / max(Gradient)
```

**Combined Weight:**
```
W_density(x,y) = IR_density(x,y) / (RGB_density(x,y) + IR_density(x,y) + ε)

W_gradient(x,y) = IR_grad(x,y) / (RGB_grad(x,y) + IR_grad(x,y) + ε)

W_IR(x,y) = 0.7 * W_density(x,y) + 0.3 * W_gradient(x,y)

Smoothed: W_IR_smooth = GaussianBlur(W_IR, kernel=21×21)
```

#### Fusion Formula

```
Fused(x,y) = W_RGB(x,y) * RGB(x,y) + W_IR(x,y) * IR_3ch(x,y)

where W_RGB = 1 - W_IR
```

#### Post-Processing

**Sharpening:**
```
Kernel_sharp = [-0.2 -0.2 -0.2]
               [-0.2  2.6 -0.2]
               [-0.2 -0.2 -0.2]

Fused_sharp = conv2d(Fused, Kernel_sharp)
```

**Adaptive Gamma Correction:**
```
mean_brightness = mean(Fused / 255)

if mean_brightness < 0.35:
    gamma = 1.0 + (0.35 - mean_brightness) * 0.6
    Fused_corrected = (Fused/255)^(1/gamma) * 255

else if mean_brightness < 0.45:
    Fused_corrected = Fused * 1.05
```

**Bilateral Filtering:**
```
Fused_final = BilateralFilter(Fused_corrected, d=7, σ_color=40, σ_space=40)
```

### Output Rules

1. **Feature-Driven**: Regions with more keypoints get higher contribution
2. **Scale Invariant**: Robust to scale and rotation differences
3. **Match Quality**: Better matched regions have higher confidence
4. **Gradient Enhancement**: Edges enhanced using multi-scale analysis
5. **Smooth Transitions**: Bilateral filtering preserves edges while smoothing

### When to Use

- ✅ Images with different viewpoints or scales
- ✅ Registration needed between RGB and IR
- ✅ Scenes with rich texture and features
- ✅ When rotation/scale invariance is important
- ✅ Speed priority: Use AKAZE (0.93s) or ORB (0.95s)
- ✅ Quality priority: Use SIFT (1.46s)

---

## Technique 4: Deep Feature-Based Fusion

### How It Works

Deep feature fusion uses pretrained CNN models (ResNet50/101, VGG19) to extract high-level semantic features, then creates attention maps to guide fusion based on feature importance.

**Algorithm Steps:**

1. **Feature Extraction**: Extract multi-scale features using CNN
   - **ResNet50**: 25.5M parameters, balanced (recommended)
   - **ResNet101**: 44.5M parameters, best quality
   - **VGG19**: 143M parameters, rich features

2. **Feature Activation Maps**: Compute spatial activation from feature tensors

3. **Multi-Scale Attention**: Combine activations from multiple layers

4. **Attention-Guided Fusion**: Blend based on attention weights

5. **Color-Preserving Enhancement**: Maintain RGB color while adding IR details

### Mathematical Rules

#### Feature Extraction (ResNet Architecture)

**Residual Block:**
```
y = F(x, {W_i}) + x

where F = residual function
      x = identity mapping
      W_i = layer weights
```

**Feature Map at Layer l:**
```
F^l(x,y) = activation of feature map at layer l, position (x,y)

Dimensions:
- layer2: H/4 × W/4 × 512
- layer3: H/8 × W/8 × 1024
- layer4: H/16 × W/16 × 2048
```

**Input Normalization:**
```
x_norm = (x/255 - μ) / σ

where μ = [0.485, 0.456, 0.406] (ImageNet mean)
      σ = [0.229, 0.224, 0.225] (ImageNet std)
```

#### Activation Map Computation

```
Activation^l(x,y) = mean_channels(F^l(x,y))

Normalized:
A^l(x,y) = (Activation^l - min(Activation^l)) / (max(Activation^l) - min(Activation^l))
```

#### Multi-Scale Attention Map

```
Attention(x,y) = Σ_l w_l * A^l_upsampled(x,y)

where w_2 = 0.3, w_3 = 0.4, w_4 = 0.3 (layer weights)

Upsampling: A^l_upsampled = resize(A^l, size=(H,W), mode='bilinear')
```

#### Relative Importance

```
A_RGB^l = Activation map from RGB features at layer l
A_IR^l = Activation map from IR features at layer l

Total_activation^l(x,y) = A_RGB^l(x,y) + A_IR^l(x,y) + ε

Importance_IR^l(x,y) = A_IR^l(x,y) / Total_activation^l(x,y)
```

#### Combined Attention Weight

```
W_IR(x,y) = Σ_l w_l * Importance_IR^l(x,y)

Smoothed: W_IR_smooth = GaussianBlur(W_IR, kernel=15×15)

Scaled: W_IR_final = W_IR_smooth * fusion_weight

where fusion_weight = 0.6 (default, controls IR contribution)
```

#### Color-Preserving Fusion (YUV Space)

**RGB to YUV Conversion:**
```
[Y]   [0.299    0.587    0.114  ] [R]
[U] = [-0.147  -0.289    0.436  ] [G]
[V]   [0.615   -0.515   -0.100  ] [B]
```

**Luminance Fusion:**
```
Y_IR = mean(IR_enhanced_3ch)

Y_fused(x,y) = (1 - W_IR(x,y)) * Y_RGB(x,y) + W_IR(x,y) * Y_IR(x,y)
```

**Chrominance Preservation:**
```
U_fused = U_RGB (keep original RGB color)
V_fused = V_RGB (keep original RGB color)
```

**YUV to RGB Conversion:**
```
[R]   [1.000   0.000    1.140  ] [Y]
[G] = [1.000  -0.395   -0.581  ] [U]
[B]   [1.000   2.032    0.000  ] [V]
```

#### IR Enhancement

**CLAHE (Contrast Limited Adaptive Histogram Equalization):**
```
IR_enhanced = CLAHE(IR, clipLimit=4.0, tileGridSize=(8,8))
```

**Brightness Normalization:**
```
brightness_RGB = mean(RGB_gray)
brightness_IR = mean(IR_enhanced)

IR_normalized = IR_enhanced * (brightness_RGB / brightness_IR) * 1.1
```

**Colorful IR Representation:**
```
IR_norm_uint8 = ((IR - min(IR)) / (max(IR) - min(IR))) * 255

IR_colored = ApplyColormap(IR_norm_uint8, COLORMAP_INFERNO)

IR_final = 0.4 * IR_colored + 0.6 * IR_grayscale_3ch
```

#### Detail Enhancement

```
IR_detail(x,y) = IR_enhanced(x,y) - GaussianBlur(IR_enhanced, σ=2.0)

Fused_enhanced(x,y) = Fused(x,y) + λ * IR_detail(x,y) * W_IR(x,y)

where λ = 0.3 (detail enhancement factor)
```

#### Edge Enhancement

```
Edges = Canny(RGB_gray, threshold1=50, threshold2=150)

Edge_contribution = Edges * 25 (amplify edge pixels)

Fused_final = Fused_enhanced + Edge_contribution
```

#### Final Post-Processing

**Adaptive Gamma Correction:**
```
mean_brightness = mean(Fused / 255)

if mean_brightness < 0.45:
    gamma = 1.0 + (0.45 - mean_brightness) * 0.6
    Fused_gamma = (Fused/255)^(1/gamma) * 255
```

**CLAHE in LAB Space:**
```
[L, A, B] = RGB2LAB(Fused_gamma)

L_enhanced = CLAHE(L, clipLimit=2.5, tileGridSize=(8,8))

Fused_final = LAB2RGB([L_enhanced, A, B])
```

### Output Rules

1. **Semantic Guidance**: High-level features guide fusion decisions
2. **Multi-Scale Integration**: Information from multiple network layers
3. **Attention-Based**: Regions with higher activation get more contribution
4. **Color Preservation**: RGB chrominance maintained in YUV space
5. **Detail Addition**: IR thermal details added to RGB base
6. **Edge Enhancement**: Strong edges from both sources preserved
7. **Adaptive Correction**: Brightness and contrast adapted per image

### When to Use

- ✅ Complex scenes requiring semantic understanding
- ✅ When high-level features are important
- ✅ Scenes with objects, people, vehicles
- ✅ Quality is priority over speed
- ✅ GPU available (3-5x speedup)
- ✅ ResNet50 recommended: 0.9s (GPU) vs 2.8s (CPU)

---

## Comparison Summary

| Technique | Processing Time | Best For | Key Advantage | Limitation |
|-----------|----------------|----------|---------------|------------|
| **Edge** | 0.06s | Fast fusion, edge-rich scenes | Fastest, simple | No semantic understanding |
| **Segment** | 0.77s (YOLOv8-GPU) | Object detection, surveillance | Semantic awareness | Needs GPU for speed |
| **SIFT** | 0.93s (AKAZE) | Different viewpoints, registration | Scale/rotation invariant | Needs good features |
| **Deep** | 0.9s (ResNet50-GPU) | Complex scenes, best quality | Semantic + attention | Needs GPU, slowest on CPU |

### Fusion Formula Comparison

**Edge-Based:**
```
Fused = (Edge_IR/(Edge_RGB + Edge_IR)) * IR + (Edge_RGB/(Edge_RGB + Edge_IR)) * RGB
```

**Segment-Based:**
```
Fused = (Mask_RGB + (1-Mask_IR)*Saliency) * RGB + Mask_IR*Saliency * IR
```

**SIFT-Based:**
```
Fused = (Density_IR/(Density_RGB + Density_IR)) * IR + (Density_RGB/(Density_RGB + Density_IR)) * RGB
```

**Deep-Based (YUV):**
```
Y_fused = (Attention_IR * Y_IR + (1-Attention_IR) * Y_RGB)
RGB_fused = YUV2RGB([Y_fused, U_RGB, V_RGB])
```

---

## General Fusion Principles

### Universal Rules

1. **Weight Normalization**: All weights sum to 1
   ```
   W_RGB + W_IR = 1
   ```

2. **Smoothness Constraint**: Gradual weight transitions
   ```
   W_smooth = GaussianBlur(W_original)
   ```

3. **Brightness Preservation**: Maintain overall brightness
   ```
   brightness_fused ≈ brightness_RGB
   ```

4. **Edge Preservation**: Strong edges from both sources
   ```
   Edge_fused ≥ max(Edge_RGB, Edge_IR)
   ```

5. **Color Preservation**: RGB color information maintained
   ```
   Chrominance_fused ≈ Chrominance_RGB
   ```

### Quality Metrics

**Signal-to-Noise Ratio (SNR):**
```
SNR = 10 * log10(Signal_power / Noise_power)
```

**Structural Similarity Index (SSIM):**
```
SSIM(x,y) = (2μxμy + C1)(2σxy + C2) / ((μx² + μy² + C1)(σx² + σy² + C2))
```

**Edge Preservation:**
```
Q_edge = Σ(w_RGB * Edge_RGB + w_IR * Edge_IR) / Σ(max(Edge_RGB, Edge_IR))
```

---

## Recommendations

### By Use Case

| Use Case | Primary | Secondary | Reason |
|----------|---------|-----------|--------|
| Real-time monitoring | Edge | SIFT-AKAZE | Speed critical |
| Object detection | Segment-YOLOv8 | Deep-ResNet50 | Semantic understanding |
| Different viewpoints | SIFT | Deep | Geometric invariance |
| Best quality | Deep-ResNet101 | Segment-DeepLabV3 | Semantic + attention |
| No GPU available | Edge | SIFT-AKAZE | CPU efficient |
| Thermal analysis | Deep | Segment | Detail preservation |

### By Hardware

**CPU Only:**
1. Edge (0.06s)
2. SIFT-AKAZE (0.93s)
3. SIFT-ORB (0.95s)
4. Deep-ResNet50 (2.8s)

**GPU Available (RTX 4050):**
1. Segment-YOLOv8-L (0.77s)
2. Deep-ResNet50 (0.9s)
3. Segment-YOLOv8-M (0.8s)
4. Segment-DeepLabV3-MobileNet (1.1s)

---

## Output File Naming

```
<technique>_<model/detector>_<input_name>.jpg

Examples:
- edge_combined_rgb1.jpg
- segment_yolov8l_rgb1.jpg
- sift_akaze_rgb1.jpg
- deep_resnet50_rgb1.jpg
```

---

## Implementation Notes

### Common Parameters

```python
# Image loading
rgb = Image.open('rgb.jpg').convert('RGB')
ir = Image.open('ir.jpg').convert('L')

# Size matching
if rgb.shape != ir.shape:
    rgb, ir = resize_to_match(rgb, ir)

# Post-processing
fused = np.clip(fused, 0, 255).astype(np.uint8)

# Saving
Image.fromarray(fused).save('output.jpg', quality=95)
```

### Performance Tips

1. **Use GPU** for Segment and Deep methods
2. **Use AKAZE** for fast SIFT-based fusion
3. **Use Edge** when speed is critical
4. **Use torch.compile** for extra 20-30% speedup
5. **Batch processing** for multiple images

---

## Evaluation Metrics for Image Fusion

### Overview

Evaluating fusion quality requires multiple metrics covering different aspects: structural similarity, information content, edge preservation, visual quality, and performance.

---

## 1. Structural Quality Metrics

### 1.1 Peak Signal-to-Noise Ratio (PSNR)

**Purpose**: Measures pixel-wise similarity between fused and reference images

**Formula:**
```
MSE = (1/(M×N)) × Σ Σ [I_ref(i,j) - I_fused(i,j)]²

PSNR = 10 × log₁₀(MAX²/MSE)

where MAX = 255 (for 8-bit images)
      M×N = image dimensions
```

**Interpretation:**
- Higher is better
- PSNR > 40 dB: Excellent quality
- PSNR 30-40 dB: Good quality
- PSNR 20-30 dB: Acceptable quality
- PSNR < 20 dB: Poor quality

**Python Implementation:**
```python
def calculate_psnr(reference, fused):
    mse = np.mean((reference.astype(float) - fused.astype(float)) ** 2)
    if mse == 0:
        return float('inf')
    max_pixel = 255.0
    psnr = 20 * np.log10(max_pixel / np.sqrt(mse))
    return psnr
```

---

### 1.2 Structural Similarity Index (SSIM)

**Purpose**: Measures perceived structural similarity

**Formula:**
```
SSIM(x,y) = [l(x,y)]^α × [c(x,y)]^β × [s(x,y)]^γ

where:
l(x,y) = (2μₓμᵧ + C₁)/(μₓ² + μᵧ² + C₁)           [luminance]
c(x,y) = (2σₓσᵧ + C₂)/(σₓ² + σᵧ² + C₂)           [contrast]
s(x,y) = (σₓᵧ + C₃)/(σₓσᵧ + C₃)                  [structure]

μₓ, μᵧ = mean values
σₓ, σᵧ = standard deviations
σₓᵧ = covariance
C₁ = (K₁L)², C₂ = (K₂L)², C₃ = C₂/2
K₁ = 0.01, K₂ = 0.03, L = 255

Typically: α = β = γ = 1
```

**Simplified SSIM:**
```
SSIM(x,y) = (2μₓμᵧ + C₁)(2σₓᵧ + C₂) / [(μₓ² + μᵧ² + C₁)(σₓ² + σᵧ² + C₂)]
```

**Interpretation:**
- Range: [-1, 1]
- SSIM = 1: Perfect structural similarity
- SSIM > 0.9: Excellent
- SSIM 0.7-0.9: Good
- SSIM < 0.7: Poor

**Python Implementation:**
```python
from skimage.metrics import structural_similarity as ssim

def calculate_ssim(reference, fused):
    # For RGB images
    if len(reference.shape) == 3:
        ssim_value = ssim(reference, fused, multichannel=True, 
                         channel_axis=2, data_range=255)
    else:
        ssim_value = ssim(reference, fused, data_range=255)
    return ssim_value
```

---

### 1.3 Multi-Scale SSIM (MS-SSIM)

**Purpose**: Captures structural similarity at multiple scales

**Formula:**
```
MS-SSIM(x,y) = [lₘ(x,y)]^αₘ × ∏ⱼ₌₁ᴹ [cⱼ(x,y)]^βⱼ × [sⱼ(x,y)]^γⱼ

where M = number of scales (typically 5)
      j = scale index
```

**Interpretation:**
- Range: [0, 1]
- MS-SSIM > 0.95: Excellent
- MS-SSIM 0.85-0.95: Good
- MS-SSIM < 0.85: Needs improvement

---

## 2. Information Theory Metrics

### 2.1 Mutual Information (MI)

**Purpose**: Measures information shared between source and fused images

**Formula:**
```
MI(A,F) = Σ Σ p(a,f) × log₂[p(a,f)/(p(a)×p(f))]

where A = source image (RGB or IR)
      F = fused image
      p(a,f) = joint probability distribution
      p(a), p(f) = marginal probability distributions
```

**Total Mutual Information:**
```
MI_total = MI(RGB,F) + MI(IR,F)
```

**Interpretation:**
- Higher is better
- MI > 2.0: Good information transfer
- MI 1.0-2.0: Moderate
- MI < 1.0: Poor information preservation

**Python Implementation:**
```python
def calculate_mutual_information(source, fused):
    # Convert to grayscale if RGB
    if len(source.shape) == 3:
        source = cv2.cvtColor(source, cv2.COLOR_RGB2GRAY)
    if len(fused.shape) == 3:
        fused = cv2.cvtColor(fused, cv2.COLOR_RGB2GRAY)
    
    # Calculate 2D histogram
    hist_2d, _, _ = np.histogram2d(source.ravel(), fused.ravel(), bins=256)
    
    # Normalize to get probabilities
    pxy = hist_2d / float(np.sum(hist_2d))
    px = np.sum(pxy, axis=1)
    py = np.sum(pxy, axis=0)
    
    # Calculate MI
    px_py = px[:, None] * py[None, :]
    nzs = pxy > 0
    mi = np.sum(pxy[nzs] * np.log2(pxy[nzs] / px_py[nzs]))
    
    return mi
```

---

### 2.2 Entropy

**Purpose**: Measures information content in images

**Formula:**
```
H(I) = -Σᵢ₌₀²⁵⁵ p(i) × log₂(p(i))

where p(i) = probability of pixel intensity i
```

**Joint Entropy:**
```
H(A,F) = -Σ Σ p(a,f) × log₂[p(a,f)]
```

**Interpretation:**
- Higher entropy = more information
- Fused image should have entropy ≥ max(H(RGB), H(IR))

**Python Implementation:**
```python
def calculate_entropy(image):
    if len(image.shape) == 3:
        image = cv2.cvtColor(image, cv2.COLOR_RGB2GRAY)
    
    hist = cv2.calcHist([image], [0], None, [256], [0, 256])
    hist = hist / hist.sum()
    
    entropy = -np.sum(hist * np.log2(hist + 1e-7))
    return entropy
```

---

### 2.3 Feature Mutual Information (FMI)

**Purpose**: Measures mutual information in feature space (edges, gradients)

**Formula:**
```
FMI = MI(Features_RGB, Features_Fused) + MI(Features_IR, Features_Fused)

where Features = edge maps or gradient magnitudes
```

---

## 3. Edge Preservation Metrics

### 3.1 Edge Preservation Index (Q^(AB/F))

**Purpose**: Measures how well edges from source images are preserved

**Formula:**
```
For each pixel (i,j):

Q^(AB/F)(i,j) = Q^(AF)(i,j) × w^A(i,j) + Q^(BF)(i,j) × w^B(i,j)

where:
Q^(AF)(i,j) = [2×SA(i,j)×SF(i,j) + C] / [SA²(i,j) + SF²(i,j) + C]

SA(i,j) = Sobel gradient strength in source A
SF(i,j) = Sobel gradient strength in fused image
w^A(i,j) = SA(i,j) / [SA(i,j) + SB(i,j)]  [relative importance]
C = small constant for stability
```

**Overall Edge Preservation:**
```
Q^(AB/F) = (1/(M×N)) × Σ Σ Q^(AB/F)(i,j)
```

**Interpretation:**
- Range: [0, 1]
- Q^(AB/F) > 0.8: Excellent edge preservation
- Q^(AB/F) 0.6-0.8: Good
- Q^(AB/F) < 0.6: Poor

**Python Implementation:**
```python
def calculate_edge_preservation(rgb, ir, fused):
    # Calculate Sobel gradients
    def sobel_strength(img):
        if len(img.shape) == 3:
            img = cv2.cvtColor(img, cv2.COLOR_RGB2GRAY)
        gx = cv2.Sobel(img, cv2.CV_64F, 1, 0, ksize=3)
        gy = cv2.Sobel(img, cv2.CV_64F, 0, 1, ksize=3)
        return np.sqrt(gx**2 + gy**2)
    
    s_rgb = sobel_strength(rgb)
    s_ir = sobel_strength(ir)
    s_fused = sobel_strength(fused)
    
    # Calculate weights
    w_rgb = s_rgb / (s_rgb + s_ir + 1e-6)
    w_ir = s_ir / (s_rgb + s_ir + 1e-6)
    
    # Calculate edge preservation
    C = 1e-4
    q_rgb = (2 * s_rgb * s_fused + C) / (s_rgb**2 + s_fused**2 + C)
    q_ir = (2 * s_ir * s_fused + C) / (s_ir**2 + s_fused**2 + C)
    
    qabf = np.mean(q_rgb * w_rgb + q_ir * w_ir)
    return qabf
```

---

### 3.2 Edge Intensity (EI)

**Purpose**: Measures edge strength in fused image

**Formula:**
```
EI = (1/(M×N)) × Σ Σ sqrt[Gx²(i,j) + Gy²(i,j)]

where Gx, Gy = Sobel gradients in x and y directions
```

**Interpretation:**
- Higher is better
- Compare with max(EI_RGB, EI_IR)
- Fused should have EI ≥ max(EI_RGB, EI_IR)

---

## 4. Visual Quality Metrics

### 4.1 Standard Deviation (SD)

**Purpose**: Measures contrast and detail richness

**Formula:**
```
SD = sqrt[(1/(M×N)) × Σ Σ (I(i,j) - μ)²]

where μ = mean intensity
```

**Interpretation:**
- Higher SD = better contrast
- Fused image should have SD ≥ max(SD_RGB, SD_IR)

---

### 4.2 Spatial Frequency (SF)

**Purpose**: Measures overall activity level

**Formula:**
```
RF = sqrt[(1/(M×N)) × Σ Σ [I(i,j) - I(i,j-1)]²]    [row frequency]

CF = sqrt[(1/(M×N)) × Σ Σ [I(i,j) - I(i-1,j)]²]    [column frequency]

SF = sqrt(RF² + CF²)
```

**Interpretation:**
- Higher SF = more spatial detail
- Fused should have SF ≥ max(SF_RGB, SF_IR)

**Python Implementation:**
```python
def calculate_spatial_frequency(image):
    if len(image.shape) == 3:
        image = cv2.cvtColor(image, cv2.COLOR_RGB2GRAY)
    
    # Row frequency
    rf = np.sqrt(np.mean((image[:, 1:] - image[:, :-1])**2))
    
    # Column frequency
    cf = np.sqrt(np.mean((image[1:, :] - image[:-1, :])**2))
    
    # Spatial frequency
    sf = np.sqrt(rf**2 + cf**2)
    return sf
```

---

### 4.3 Average Gradient (AG)

**Purpose**: Measures sharpness and detail clarity

**Formula:**
```
AG = (1/(M×N)) × Σ Σ sqrt[(ΔIx²(i,j) + ΔIy²(i,j))/2]

where ΔIx = I(i,j+1) - I(i,j)
      ΔIy = I(i+1,j) - I(i,j)
```

**Interpretation:**
- Higher AG = sharper image
- Fused should have AG ≥ max(AG_RGB, AG_IR)

---

## 5. Fusion-Specific Metrics

### 5.1 Fusion Factor (FF)

**Purpose**: Measures contribution balance from both sources

**Formula:**
```
FF = |MI(RGB,Fused) - MI(IR,Fused)| / [MI(RGB,Fused) + MI(IR,Fused)]
```

**Interpretation:**
- Range: [0, 1]
- FF → 0: Balanced contribution (ideal)
- FF → 1: Unbalanced (one source dominates)

---

### 5.2 Fusion Quality Index (Q₀)

**Purpose**: Comprehensive fusion quality measure

**Formula:**
```
Q₀ = (1/(M×N)) × Σ Σ [λ(i,j)×Qg(i,j) + (1-λ(i,j))×Qa(i,j)]

where:
Qg = gradient-based quality
Qa = saliency-based quality
λ = coefficient based on saliency
```

**Interpretation:**
- Range: [0, 1]
- Q₀ > 0.7: Good fusion quality
- Q₀ < 0.5: Poor fusion quality

---

### 5.3 Nonlinear Correlation Coefficient (CC)

**Purpose**: Measures correlation between source and fused images

**Formula:**
```
CC(A,F) = Σ Σ [(A(i,j) - μA) × (F(i,j) - μF)] / 
          sqrt[Σ Σ (A(i,j) - μA)² × Σ Σ (F(i,j) - μF)²]
```

**Interpretation:**
- Range: [-1, 1]
- CC > 0.8: Strong correlation
- Measure for both RGB and IR sources

---

## 6. Performance Metrics

### 6.1 Processing Time

**Formula:**
```
Total_Time = T_load + T_process + T_save

FPS = 1 / Total_Time

Throughput = (Image_Width × Image_Height) / Total_Time  [pixels/second]
```

**Benchmarks (1280×1024 images):**
- Real-time: > 30 FPS (< 0.033s)
- Interactive: > 10 FPS (< 0.1s)
- Acceptable: > 1 FPS (< 1.0s)

---

### 6.2 Memory Usage

**Formula:**
```
Memory_RGB = Width × Height × 3 × bytes_per_pixel
Memory_IR = Width × Height × 1 × bytes_per_pixel
Memory_Fused = Width × Height × 3 × bytes_per_pixel

Total_Memory = Memory_RGB + Memory_IR + Memory_Fused + Overhead
```

**Example (1280×1024, 8-bit):**
- RGB: 3.75 MB
- IR: 1.25 MB
- Fused: 3.75 MB
- Total: ~10-15 MB (with overhead)

---

### 6.3 Speedup Factor

**Formula:**
```
Speedup = Time_baseline / Time_optimized

Efficiency = Speedup / Number_of_cores (for parallel processing)
```

---

## 7. Comprehensive Evaluation Framework

### 7.1 Weighted Overall Score

**Formula:**
```
Overall_Score = w₁×SSIM + w₂×(MI_total/5) + w₃×Q^(AB/F) + 
                w₄×(SF/SF_max) + w₅×(1-FF)

Typical weights:
w₁ = 0.3  (structural quality)
w₂ = 0.25 (information content)
w₃ = 0.25 (edge preservation)
w₄ = 0.1  (visual quality)
w₅ = 0.1  (balance)
```

**Interpretation:**
- Score > 0.8: Excellent
- Score 0.6-0.8: Good
- Score < 0.6: Needs improvement

---

### 7.2 Metric Comparison Table Template

| Metric | RGB | IR | Fused | Ideal | Score |
|--------|-----|----|----|-------|-------|
| PSNR (dB) | - | - | XX | >40 | ✓/✗ |
| SSIM | - | - | XX | >0.9 | ✓/✗ |
| MI | - | - | XX | >2.0 | ✓/✗ |
| Entropy | X.X | X.X | XX | ≥max | ✓/✗ |
| Q^(AB/F) | - | - | XX | >0.8 | ✓/✗ |
| SF | X.X | X.X | XX | ≥max | ✓/✗ |
| AG | X.X | X.X | XX | ≥max | ✓/✗ |
| SD | XX | XX | XX | ≥max | ✓/✗ |
| Time (s) | - | - | XX | <1.0 | ✓/✗ |

---

## 8. Evaluation Python Script

### Complete Evaluation Function

```python
import cv2
import numpy as np
from skimage.metrics import structural_similarity as ssim
from skimage.metrics import peak_signal_noise_ratio as psnr
import time

class FusionEvaluator:
    def __init__(self, rgb, ir, fused):
        self.rgb = rgb
        self.ir = ir
        self.fused = fused
        self.results = {}
    
    def evaluate_all(self):
        """Run all evaluation metrics"""
        print("Evaluating fusion quality...")
        
        # Structural quality
        self.results['SSIM'] = self.calculate_ssim()
        self.results['PSNR_RGB'] = self.calculate_psnr(self.rgb)
        self.results['PSNR_IR'] = self.calculate_psnr(self.ir)
        
        # Information theory
        self.results['MI_RGB'] = self.mutual_information(self.rgb)
        self.results['MI_IR'] = self.mutual_information(self.ir)
        self.results['MI_Total'] = self.results['MI_RGB'] + self.results['MI_IR']
        self.results['Entropy_Fused'] = self.entropy(self.fused)
        self.results['Entropy_RGB'] = self.entropy(self.rgb)
        self.results['Entropy_IR'] = self.entropy(self.ir)
        
        # Edge preservation
        self.results['Edge_Preservation'] = self.edge_preservation()
        
        # Visual quality
        self.results['SF_Fused'] = self.spatial_frequency(self.fused)
        self.results['SF_RGB'] = self.spatial_frequency(self.rgb)
        self.results['SF_IR'] = self.spatial_frequency(self.ir)
        self.results['SD_Fused'] = np.std(self.fused)
        self.results['AG_Fused'] = self.average_gradient(self.fused)
        
        # Fusion specific
        self.results['Fusion_Factor'] = self.fusion_factor()
        
        return self.results
    
    def calculate_ssim(self):
        if len(self.rgb.shape) == 3:
            return ssim(self.rgb, self.fused, multichannel=True, 
                       channel_axis=2, data_range=255)
        else:
            return ssim(self.rgb, self.fused, data_range=255)
    
    def calculate_psnr(self, reference):
        if reference.shape != self.fused.shape:
            return 0.0
        return psnr(reference, self.fused, data_range=255)
    
    def mutual_information(self, source):
        src_gray = cv2.cvtColor(source, cv2.COLOR_RGB2GRAY) if len(source.shape) == 3 else source
        fused_gray = cv2.cvtColor(self.fused, cv2.COLOR_RGB2GRAY) if len(self.fused.shape) == 3 else self.fused
        
        hist_2d, _, _ = np.histogram2d(src_gray.ravel(), fused_gray.ravel(), bins=256)
        pxy = hist_2d / float(np.sum(hist_2d))
        px = np.sum(pxy, axis=1)
        py = np.sum(pxy, axis=0)
        px_py = px[:, None] * py[None, :]
        
        nzs = pxy > 0
        return np.sum(pxy[nzs] * np.log2(pxy[nzs] / px_py[nzs]))
    
    def entropy(self, image):
        gray = cv2.cvtColor(image, cv2.COLOR_RGB2GRAY) if len(image.shape) == 3 else image
        hist = cv2.calcHist([gray], [0], None, [256], [0, 256])
        hist = hist / hist.sum()
        return -np.sum(hist * np.log2(hist + 1e-7))
    
    def edge_preservation(self):
        def sobel_strength(img):
            gray = cv2.cvtColor(img, cv2.COLOR_RGB2GRAY) if len(img.shape) == 3 else img
            gx = cv2.Sobel(gray, cv2.CV_64F, 1, 0, ksize=3)
            gy = cv2.Sobel(gray, cv2.CV_64F, 0, 1, ksize=3)
            return np.sqrt(gx**2 + gy**2)
        
        s_rgb = sobel_strength(self.rgb)
        s_ir = sobel_strength(self.ir)
        s_fused = sobel_strength(self.fused)
        
        w_rgb = s_rgb / (s_rgb + s_ir + 1e-6)
        w_ir = s_ir / (s_rgb + s_ir + 1e-6)
        
        C = 1e-4
        q_rgb = (2 * s_rgb * s_fused + C) / (s_rgb**2 + s_fused**2 + C)
        q_ir = (2 * s_ir * s_fused + C) / (s_ir**2 + s_fused**2 + C)
        
        return np.mean(q_rgb * w_rgb + q_ir * w_ir)
    
    def spatial_frequency(self, image):
        gray = cv2.cvtColor(image, cv2.COLOR_RGB2GRAY) if len(image.shape) == 3 else image
        rf = np.sqrt(np.mean((gray[:, 1:] - gray[:, :-1])**2))
        cf = np.sqrt(np.mean((gray[1:, :] - gray[:-1, :])**2))
        return np.sqrt(rf**2 + cf**2)
    
    def average_gradient(self, image):
        gray = cv2.cvtColor(image, cv2.COLOR_RGB2GRAY) if len(image.shape) == 3 else image
        dx = gray[:, 1:] - gray[:, :-1]
        dy = gray[1:, :] - gray[:-1, :]
        return np.mean(np.sqrt((dx[:-1, :]**2 + dy[:, :-1]**2) / 2))
    
    def fusion_factor(self):
        mi_rgb = self.results.get('MI_RGB', 0)
        mi_ir = self.results.get('MI_IR', 0)
        return abs(mi_rgb - mi_ir) / (mi_rgb + mi_ir + 1e-6)
    
    def print_report(self):
        """Print formatted evaluation report"""
        print("\n" + "="*60)
        print("FUSION QUALITY EVALUATION REPORT")
        print("="*60)
        
        print("\n1. Structural Quality:")
        print(f"   SSIM:           {self.results['SSIM']:.4f} (>0.9 excellent)")
        print(f"   PSNR (RGB):     {self.results['PSNR_RGB']:.2f} dB")
        print(f"   PSNR (IR):      {self.results['PSNR_IR']:.2f} dB")
        
        print("\n2. Information Content:")
        print(f"   MI (RGB):       {self.results['MI_RGB']:.4f}")
        print(f"   MI (IR):        {self.results['MI_IR']:.4f}")
        print(f"   MI (Total):     {self.results['MI_Total']:.4f} (>2.0 good)")
        print(f"   Entropy:        {self.results['Entropy_Fused']:.4f}")
        
        print("\n3. Edge Preservation:")
        print(f"   Q^(AB/F):       {self.results['Edge_Preservation']:.4f} (>0.8 excellent)")
        
        print("\n4. Visual Quality:")
        print(f"   Spatial Freq:   {self.results['SF_Fused']:.4f}")
        print(f"   Std Dev:        {self.results['SD_Fused']:.4f}")
        print(f"   Avg Gradient:   {self.results['AG_Fused']:.4f}")
        
        print("\n5. Fusion Specific:")
        print(f"   Fusion Factor:  {self.results['Fusion_Factor']:.4f} (closer to 0 is better)")
        
        print("\n" + "="*60)

# Usage example:
"""
rgb = cv2.imread('rgb.jpg')
rgb = cv2.cvtColor(rgb, cv2.COLOR_BGR2RGB)
ir = cv2.imread('ir.jpg', cv2.IMREAD_GRAYSCALE)
fused = cv2.imread('fused.jpg')
fused = cv2.cvtColor(fused, cv2.COLOR_BGR2RGB)

evaluator = FusionEvaluator(rgb, ir, fused)
results = evaluator.evaluate_all()
evaluator.print_report()
"""
```

---

## 9. Technique-Specific Evaluation

### Edge-Based Fusion
**Primary Metrics:**
- Edge Preservation (Q^(AB/F)) > 0.8
- Average Gradient (AG) improvement
- Processing time < 0.1s

### Segment-Based Fusion
**Primary Metrics:**
- SSIM > 0.85
- Mutual Information > 2.0
- Object detection accuracy (mAP)

### SIFT-Based Fusion
**Primary Metrics:**
- Feature match quality
- Spatial Frequency (SF) improvement
- Registration accuracy (RMSE)

### Deep Feature Fusion
**Primary Metrics:**
- SSIM > 0.9
- Mutual Information > 2.5
- Visual quality (subjective evaluation)

---

## 10. Benchmark Targets for Your Project

| Metric | Minimum | Good | Excellent | Your Target |
|--------|---------|------|-----------|-------------|
| SSIM | 0.70 | 0.85 | 0.90+ | ≥0.85 |
| MI Total | 1.5 | 2.5 | 3.0+ | ≥2.0 |
| Q^(AB/F) | 0.60 | 0.75 | 0.85+ | ≥0.75 |
| Entropy | 6.0 | 6.5 | 7.0+ | ≥6.5 |
| SF Ratio | 1.0 | 1.1 | 1.2+ | ≥1.05 |
| Time (s) | <5.0 | <1.0 | <0.5 | <2.0 |
| Overall Score | 0.60 | 0.75 | 0.85+ | ≥0.75 |

**Quality Grades:**
- A+ (Excellent): Overall Score ≥ 0.85
- A (Very Good): Overall Score ≥ 0.75
- B (Good): Overall Score ≥ 0.65
- C (Acceptable): Overall Score ≥ 0.55
- F (Poor): Overall Score < 0.55

---

## Conclusion

Each fusion technique has unique strengths:

- **Edge**: Fastest, edge-focused
- **Segment**: Semantic, object-aware
- **SIFT**: Geometric invariance, feature-rich
- **Deep**: Best quality, semantic + attention

Choose based on your specific requirements for speed, quality, and computational resources.
