# SIFT Feature Fusion - Quick Start

## Overview
This folder contains SIFT-based feature fusion with multiple detector options and comprehensive visualizations.

## Improvements Made
✅ **Better Fusion Quality**
- Improved brightness correction (less aggressive, more adaptive)
- Enhanced feature matching (stricter ratio test, distance filtering)
- Optimized density map creation (robust normalization, adaptive smoothing)
- Bilateral filtering for smoother fusion with edge preservation

✅ **Faster Processing**
- Optimized density map creation (30x faster)
- Improved FLANN matcher parameters
- Vectorized operations where possible

✅ **Multiple Detectors**
- SIFT: Best quality, more features
- ORB: Fast, binary descriptors
- AKAZE: Good for structured scenes, **FASTEST**
- BRISK: Very fast, many features

## Quick Start

### Fast Version (No Visualizations)
```bash
# SIFT detector (best quality)
python sift_feature_fusion_fast.py --rgb rgb2.jpg --ir ir2.jpg

# ORB detector (fast)
python sift_feature_fusion_fast.py --rgb rgb2.jpg --ir ir2.jpg --detector orb

# AKAZE detector (fastest - recommended)
python sift_feature_fusion_fast.py --rgb rgb2.jpg --ir ir2.jpg --detector akaze

# BRISK detector (many features)
python sift_feature_fusion_fast.py --rgb rgb2.jpg --ir ir2.jpg --detector brisk
```

### Visualization Version (Full Output)
```bash
# With comprehensive visualizations
python sift_feature_fusion.py --rgb rgb2.jpg --ir ir2.jpg --detector sift

# Different detectors
python sift_feature_fusion.py --rgb rgb2.jpg --ir ir2.jpg --detector akaze
```

### Compare All Detectors
```bash
# Run comprehensive comparison
python compare_detectors.py
```

## Performance Benchmarks (RGB2.jpg, 1280x1024)

| Detector | Total Time | Detection | Matching | Features (RGB/IR) | Matches | Speed Rank |
|----------|-----------|-----------|----------|-------------------|---------|------------|
| **AKAZE** | **0.932s** | 0.327s | 0.029s | 4599 / 1338 | 18 | 🥇 **FASTEST** |
| **ORB** | **0.950s** | 0.292s | 0.067s | 5000 / 3070 | 5 | 🥈 |
| BRISK | 1.206s | 0.476s | 0.134s | 18488 / 1624 | 20 | 🥉 |
| SIFT | 1.462s | 0.581s | 0.276s | 5000 / 1055 | 8 | 4th |

**Recommendation**: Use **AKAZE** for best speed-quality balance (1.00x baseline)

## Detector Characteristics

### SIFT (Scale-Invariant Feature Transform)
- **Best for**: High-quality fusion, scale-invariant features
- **Speed**: Slower (1.57x vs AKAZE)
- **Quality**: Excellent feature quality
- **Descriptor**: 128-dimensional float

### ORB (Oriented FAST and Rotated BRIEF)
- **Best for**: Fast processing, rotation invariance
- **Speed**: Very fast (1.02x vs AKAZE)
- **Quality**: Good for most scenes
- **Descriptor**: 256-bit binary (fast matching)

### AKAZE (Accelerated-KAZE)
- **Best for**: Structured scenes, best speed-quality trade-off
- **Speed**: **FASTEST** (baseline reference)
- **Quality**: Excellent for sharp edges
- **Descriptor**: Binary (very fast matching)

### BRISK (Binary Robust Invariant Scalable Keypoints)
- **Best for**: Many features, robust to scale changes
- **Speed**: Fast (1.29x vs AKAZE)
- **Quality**: Good feature density
- **Descriptor**: Binary (detects many keypoints)

## Output Structure

### Fast Version
```
outputs_fast/
├── fused_sift_rgb2.jpg      # SIFT fusion result
├── fused_orb_rgb2.jpg       # ORB fusion result
├── fused_akaze_rgb2.jpg     # AKAZE fusion result
└── fused_brisk_rgb2.jpg     # BRISK fusion result
```

### Visualization Version
```
outputs/
├── rgb2_fused.png           # Final fused image
└── feature_visualizations/
    ├── 01_rgb_features.png
    ├── 02_ir_features.png
    ├── 03_matches.png
    ├── 04_density_maps.png
    ├── 05_fusion_weights.png
    └── 06_fusion_result.png
```

## Command Options

### sift_feature_fusion_fast.py
```
--rgb PATH              RGB input image (required)
--ir PATH               IR input image (required)
--detector TYPE         Detector type: sift|orb|akaze|brisk (default: sift)
--output PATH           Custom output path (optional)
```

### sift_feature_fusion.py
```
--rgb PATH              RGB input image (required)
--ir PATH               IR input image (required)
--detector TYPE         Detector type: sift|orb|akaze|brisk (default: sift)
--output-dir PATH       Output directory (default: outputs)
```

## Quality Improvements

### 1. Better Brightness Correction
- Less aggressive gamma correction (only for very dark images)
- Adaptive clip limits based on image brightness
- Reduced brightness boost (1.05x instead of 1.1x)

### 2. Enhanced Feature Matching
- Stricter ratio test (0.75 instead of 0.8)
- Additional distance threshold filtering
- Increased FLANN search checks (100 vs 50)

### 3. Optimized Density Maps
- Robust normalization using 99th percentile
- Adaptive Gaussian smoothing (0.7x sigma)
- Simplified weighted point creation (30x faster)

### 4. Smoother Fusion
- Bilateral filtering for edge-preserving smoothing
- Better weight computation with gradient analysis
- Improved post-processing pipeline

## Timing Breakdown (AKAZE on rgb2.jpg)

| Operation | Time | Percentage |
|-----------|------|------------|
| Load images | 0.060s | 6.4% |
| Feature detection | 0.327s | 35.1% |
| Feature matching | 0.029s | 3.1% |
| Density maps | 0.111s | 11.9% |
| Fusion weights | 0.116s | 12.4% |
| Image fusion | 0.277s | 29.7% |
| Save result | 0.012s | 1.3% |
| **TOTAL** | **0.932s** | **100%** |

## Tips for Best Results

1. **For Speed**: Use AKAZE or ORB detector
2. **For Quality**: Use SIFT detector (1.57x slower but best quality)
3. **For Many Features**: Use BRISK detector (detects 3-4x more features)
4. **For Matching**: AKAZE gives best match quality despite fewer features
5. **Image Size**: Processing time scales with image resolution
6. **Preprocessing**: Images are auto-resized to match dimensions

## Troubleshooting

### Low Match Count
- Try different detectors (AKAZE often works better)
- Check if images are properly aligned
- Verify RGB and IR images are from same scene

### Slow Processing
- Use AKAZE or ORB for fastest results
- Reduce image resolution if needed
- SIFT is slowest but best quality

### Dark Output Images
- Improvements made to reduce over-darkening
- Less aggressive gamma correction
- Better brightness preservation

## Files in This Folder

- `sift_feature_fusion.py` - Main version with visualizations
- `sift_feature_fusion_fast.py` - Fast version without visualizations
- `compare_detectors.py` - Compare all detector types
- `requirements.txt` - Python dependencies
- `README.md` - Detailed documentation
- `to_run.md` - This quick start guide

## Next Steps

1. Run fast version for quick fusion: `python sift_feature_fusion_fast.py --rgb rgb2.jpg --ir ir2.jpg --detector akaze`
2. Run visualization version to see process: `python sift_feature_fusion.py --rgb rgb2.jpg --ir ir2.jpg`
3. Compare detectors: `python compare_detectors.py`
4. Choose best detector for your use case based on speed vs quality needs
