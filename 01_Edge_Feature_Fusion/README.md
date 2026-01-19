# Edge Feature-Based RGB-IR Fusion

## Overview
This approach uses edge features (Sobel, Canny, Laplacian) to guide the fusion of RGB and IR images. Strong edges from both modalities are combined to enhance object boundaries, crucial for object detection.

## Key Features
- **Multi-Scale Edge Detection**: Extracts edges using Sobel, Canny, and Laplacian operators
- **Adaptive Weight Computation**: Automatically adjusts fusion weights based on local edge strength
- **Color Preservation**: Maintains natural color appearance while adding IR information
- **Contrast Enhancement**: Applies CLAHE to enhance object visibility

## Installation
```bash
pip install numpy opencv-python pillow
```

## Usage

### Single Image Fusion
```bash
python edge_feature_fusion.py --rgb path/to/rgb.jpg --ir path/to/ir.jpg --output_dir outputs
```

### Batch Processing
```bash
python edge_feature_fusion.py --rgb_dir path/to/rgb_folder --ir_dir path/to/ir_folder --output_dir outputs
```

### Advanced Parameters
```bash
python edge_feature_fusion.py \
    --rgb_dir rgb_images \
    --ir_dir ir_images \
    --edge_weight 0.7 \
    --color_preserve 0.6 \
    --output_dir outputs
```

## Parameters
- `--edge_weight`: Control IR contribution (0-1, default: 0.7)
- `--color_preserve`: Color preservation factor (0-1, default: 0.6)

## Output
- Fused images saved to `outputs/` folder
- Metadata JSON with fusion statistics
