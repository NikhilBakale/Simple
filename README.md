# Feature-Based RGB-IR Image Fusion for Object Detection

## Overview
This repository contains four feature-based approaches to fuse RGB and IR (infrared/thermal) images for improved object detection. Each approach extracts different types of features to guide the fusion process.

## Project Goal
Enhance object detection performance by combining complementary information from RGB (color, texture) and IR (thermal signatures) images using feature-based fusion techniques.

## Approaches

### 1. Edge Feature Fusion
**Location**: `01_Edge_Feature_Fusion/`

Extracts edge features (Sobel, Canny, Laplacian) from both modalities and uses edge strength to guide fusion.

**Key Characteristics**:
- Fast and lightweight
- No deep learning required
- Great for scenes with strong edges
- Preserves object boundaries

**Best For**: Real-time applications, edge devices, scenes with clear boundaries

---

### 2. Segment Feature Fusion
**Location**: `02_Segment_Feature_Fusion/`

Uses semantic segmentation (DeepLabV3) to identify objects and apply different fusion strategies for objects vs. background.

**Key Characteristics**:
- Object-aware fusion
- Requires PyTorch
- Stronger IR weight for detected objects
- Preserves background naturalness

**Best For**: Scenes with people/vehicles, applications requiring object focus

---

### 3. SIFT Feature Fusion
**Location**: `03_SIFT_Feature_Fusion/`

Uses SIFT keypoints and descriptors to create feature density maps that guide adaptive fusion.

**Key Characteristics**:
- Scale-invariant features
- No deep learning required
- Feature matching between modalities
- Enhances salient regions

**Best For**: Textured scenes, multi-scale objects, feature-rich environments

---

### 4. Deep Feature Fusion
**Location**: `04_Deep_Feature_Fusion/`

Extracts deep semantic features using ResNet50 and uses multi-scale attention maps to guide fusion.

**Key Characteristics**:
- Semantic understanding
- Multi-scale feature fusion
- Attention mechanism
- Requires PyTorch and GPU (recommended)

**Best For**: Complex scenes, multiple objects, when semantic understanding is important

---

## Quick Start

### Installation

#### Minimum Requirements (Edge + SIFT)
```bash
pip install numpy opencv-python opencv-contrib-python pillow
```

#### Full Requirements (All Approaches)
```bash
pip install -r requirements.txt
```

### Usage

Each approach has the same command-line interface:

```bash
# Single image pair
cd 01_Edge_Feature_Fusion
python edge_feature_fusion.py --rgb path/to/rgb.jpg --ir path/to/ir.jpg

# Batch processing
python edge_feature_fusion.py --rgb_dir path/to/rgb_folder --ir_dir path/to/ir_folder
```

Output fused images are saved to the `outputs/` folder within each approach directory.

---

## Comparison

| Approach | Speed | GPU Required | Memory | Accuracy | Use Case |
|----------|-------|--------------|--------|----------|----------|
| Edge | ⚡⚡⚡ | No | Low | Good | Real-time, edge devices |
| Segment | ⚡⚡ | Recommended | Medium | Very Good | Object-centric scenes |
| SIFT | ⚡⚡ | No | Low | Good | Textured scenes |
| Deep | ⚡ | Recommended | High | Excellent | Complex scenes |

---

## Folder Structure

```
Feature_Fusion/
├── 01_Edge_Feature_Fusion/
│   ├── edge_feature_fusion.py
│   ├── README.md
│   └── outputs/
├── 02_Segment_Feature_Fusion/
│   ├── segment_feature_fusion.py
│   ├── README.md
│   └── outputs/
├── 03_SIFT_Feature_Fusion/
│   ├── sift_feature_fusion.py
│   ├── README.md
│   └── outputs/
├── 04_Deep_Feature_Fusion/
│   ├── deep_feature_fusion.py
│   ├── README.md
│   └── outputs/
├── README.md (this file)
└── requirements.txt
```

---

## Workflow

1. **Choose Approach**: Based on your requirements (speed vs. accuracy, resources available)
2. **Prepare Data**: Organize RGB and IR images in separate folders with matching filenames
3. **Run Fusion**: Execute the chosen fusion script
4. **Review Results**: Check the `outputs/` folder for fused images
5. **Use for Detection**: Feed fused images into your object detection model

---

## Data Requirements

- RGB and IR images should be aligned (spatially registered)
- Images should have matching filenames (e.g., `image001.jpg` in both folders)
- Supported formats: `.jpg`, `.png`
- Images will be automatically resized to match dimensions

---

## Performance Tips

### Edge Feature Fusion
- Adjust `--edge_weight` (0-1) to control IR contribution
- Use `--color_preserve` (0-1) to maintain RGB color

### Segment Feature Fusion
- Use `--object_weight` (0-1) for object regions
- Use `--background_weight` (0-1) for background regions
- Add `--no_gpu` for CPU-only processing

### SIFT Feature Fusion
- Increase `--nfeatures` for more keypoints (slower but more detailed)
- Adjust `--feature_weight` (0-1) for feature density influence

### Deep Feature Fusion
- Requires GPU for reasonable speed
- Use `--no_attention` for faster processing (uniform weights)
- Adjust `--fusion_weight` (0-1) for overall IR contribution

---

## Datasets

These fusion methods work with various RGB-IR datasets:

- **FLIR ADAS**: Automotive thermal dataset
- **LLVIP**: Low-light visible-infrared paired dataset
- **KAIST Multispectral**: Pedestrian detection dataset
- **MFAD**: Multispectral fusion and detection dataset

---

## Citation

If you use this code for research, please cite appropriately and acknowledge the following:
- DeepLabV3: Chen et al., "Rethinking Atrous Convolution for Semantic Image Segmentation"
- ResNet: He et al., "Deep Residual Learning for Image Recognition"
- SIFT: Lowe, "Distinctive Image Features from Scale-Invariant Keypoints"

---

## Future Work

- [ ] Add GAN-based fusion approach
- [ ] Implement real-time video fusion
- [ ] Add quantitative evaluation metrics
- [ ] Integration with object detection frameworks (YOLO, Faster R-CNN)
- [ ] Support for raw thermal data (temperature values)

---

## License

This project is for research and educational purposes. Please ensure proper attribution when using or modifying this code.

---

## Contact & Support

For questions or issues:
1. Check individual README files in each approach folder
2. Review parameter descriptions in script help: `python script.py --help`
3. Ensure proper installation of dependencies

---

## Acknowledgments

This work is part of a DRDO project focused on improving object detection using multimodal image fusion techniques.
"# Sample-Fusion" 
