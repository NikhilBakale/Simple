# SIFT Feature-Based RGB-IR Fusion

## Overview
Uses SIFT (Scale-Invariant Feature Transform) to detect keypoints and create feature density maps. Regions with rich texture and structural features get adaptive fusion weights, enhancing salient areas important for object detection.

## Key Features
- **SIFT Keypoint Detection**: Scale-invariant feature extraction
- **Feature Density Maps**: Spatial distribution of features guides fusion
- **Adaptive Weighting**: More features = stronger fusion
- **Salient Region Enhancement**: Boost visibility of important areas

## Installation
```bash
pip install numpy opencv-python opencv-contrib-python pillow
```

## Usage

### Single Image Fusion
```bash
python sift_feature_fusion.py --rgb path/to/rgb.jpg --ir path/to/ir.jpg --output_dir outputs
```

### Batch Processing
```bash
python sift_feature_fusion.py --rgb_dir path/to/rgb_folder --ir_dir path/to/ir_folder --output_dir outputs
```

### Advanced Parameters
```bash
python sift_feature_fusion.py \
    --rgb_dir rgb_images \
    --ir_dir ir_images \
    --nfeatures 500 \
    --feature_weight 0.75 \
    --output_dir outputs
```

## Parameters
- `--nfeatures`: Number of SIFT features to detect (default: 500)
- `--feature_weight`: Feature density influence (0-1, default: 0.75)

## How It Works
1. **Feature Detection**: SIFT detects keypoints in both RGB and IR
2. **Density Mapping**: Creates spatial maps of feature concentration
3. **Weight Computation**: IR weight proportional to IR feature density
4. **Fusion**: Weighted blend with salient region enhancement

## Output
- Fused images in `outputs/` folder
- Feature visualization in `outputs/visualizations/`
- JSON metadata with keypoint counts and matching statistics

## Best For
- Images with rich texture and structure
- Scenes with distinct objects and patterns
- Applications requiring feature-level understanding
