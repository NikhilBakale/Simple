# Deep Feature-Based RGB-IR Fusion

## Overview
Uses deep neural networks (ResNet50) to extract high-level semantic features. Multi-scale feature activation maps guide fusion, with attention mechanism to focus on semantically important regions.

## Key Features
- **ResNet50 Backbone**: Pretrained on ImageNet for robust feature extraction
- **Multi-Scale Features**: Extracts features from layers 2, 3, and 4
- **Attention Mechanism**: Learns importance of different regions
- **Semantic-Aware**: Understands object-level context

## Installation
```bash
pip install numpy opencv-python pillow torch torchvision
```

For CPU-only:
```bash
pip install torch torchvision --index-url https://download.pytorch.org/whl/cpu
```

## Usage

### Single Image Fusion
```bash
python deep_feature_fusion.py --rgb path/to/rgb.jpg --ir path/to/ir.jpg --output_dir outputs
```

### Batch Processing
```bash
python deep_feature_fusion.py --rgb_dir path/to/rgb_folder --ir_dir path/to/ir_folder --output_dir outputs
```

### Advanced Parameters
```bash
python deep_feature_fusion.py \
    --rgb_dir rgb_images \
    --ir_dir ir_images \
    --fusion_weight 0.7 \
    --output_dir outputs
```

### CPU-Only Mode
```bash
python deep_feature_fusion.py --rgb_dir rgb --ir_dir ir --no_gpu
```

### Without Attention
```bash
python deep_feature_fusion.py --rgb_dir rgb --ir_dir ir --no_attention
```

## Parameters
- `--fusion_weight`: IR contribution strength (0-1, default: 0.7)
- `--no_attention`: Disable attention mechanism (use uniform weights)
- `--no_gpu`: Run on CPU instead of GPU

## How It Works
1. **Feature Extraction**: ResNet50 extracts features at multiple scales
2. **Activation Maps**: Computes spatial activation from features
3. **Attention Computation**: Determines which regions need more IR
4. **Multi-Scale Fusion**: Combines information from all scales
5. **Final Blend**: Weighted fusion guided by attention map

## Output
- Fused images in `outputs/` folder
- Attention visualizations (optional)
- JSON metadata with weight statistics

## Best For
- Complex scenes with multiple objects
- Semantic understanding required
- High-level feature matching
- Object detection tasks

## Fallback Mode
If PyTorch is not available, uses Gaussian pyramid as fallback feature extraction.
