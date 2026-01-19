# Segment Feature-Based RGB-IR Fusion

## Overview
Uses semantic segmentation (DeepLabV3) to identify object regions and applies different fusion strategies for objects vs. background. Objects get stronger IR fusion to enhance thermal signatures for detection.

## Key Features
- **DeepLabV3 Segmentation**: Pretrained on COCO dataset
- **Object-Aware Fusion**: Different weights for objects and background
- **Category-Specific**: Targets person, vehicle, and animal categories
- **Smooth Boundaries**: Gaussian blur for natural transitions

## Installation
```bash
pip install numpy opencv-python pillow torch torchvision
```

Note: For CPU-only: `pip install torch torchvision --index-url https://download.pytorch.org/whl/cpu`

## Usage

### Single Image Fusion
```bash
python segment_feature_fusion.py --rgb path/to/rgb.jpg --ir path/to/ir.jpg --output_dir outputs
```

### Batch Processing
```bash
python segment_feature_fusion.py --rgb_dir path/to/rgb_folder --ir_dir path/to/ir_folder --output_dir outputs
```

### Advanced Parameters
```bash
python segment_feature_fusion.py \
    --rgb_dir rgb_images \
    --ir_dir ir_images \
    --object_weight 0.8 \
    --background_weight 0.3 \
    --output_dir outputs
```

### CPU-Only Mode
```bash
python segment_feature_fusion.py --rgb_dir rgb --ir_dir ir --no_gpu
```

## Parameters
- `--object_weight`: IR contribution for object regions (0-1, default: 0.8)
- `--background_weight`: IR contribution for background (0-1, default: 0.3)
- `--no_gpu`: Run on CPU instead of GPU

## Output
- Fused images in `outputs/` folder
- JSON metadata with segmentation info and fusion statistics

## Fallback Mode
If PyTorch is not available, uses traditional CV methods (GrabCut, edge detection) for segmentation.
