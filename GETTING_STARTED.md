# Getting Started with Feature-Based RGB-IR Fusion

## Quick Start Guide

### Step 1: Installation

Navigate to the Feature_Fusion folder:
```bash
cd "g:\DRDO project\project\Feature_Fusion"
```

Install dependencies:

**Option A: Minimal (Edge + SIFT only, no deep learning)**
```bash
pip install numpy opencv-python opencv-contrib-python pillow
```

**Option B: Full (All approaches including deep learning)**
```bash
pip install -r requirements.txt
```

### Step 2: Test with Single Image Pair

Let's test each approach with a single image pair:

#### Edge Feature Fusion (Fastest, No GPU)
```bash
cd 01_Edge_Feature_Fusion
python edge_feature_fusion.py --rgb "..\..\Segment fusion\rgb3.jpg" --ir "..\..\Segment fusion\ir3.jpg" --output_dir outputs
cd ..
```

#### Segment Feature Fusion (Requires PyTorch)
```bash
cd 02_Segment_Feature_Fusion
python segment_feature_fusion.py --rgb "..\..\Segment fusion\rgb3.jpg" --ir "..\..\Segment fusion\ir3.jpg" --output_dir outputs --no_gpu
cd ..
```

#### SIFT Feature Fusion (No GPU)
```bash
cd 03_SIFT_Feature_Fusion
python sift_feature_fusion.py --rgb "..\..\Segment fusion\rgb3.jpg" --ir "..\..\Segment fusion\ir3.jpg" --output_dir outputs
python sift_feature_fusion.py --rgb rgb2.jpg --ir ir2.jpg --output_dir outputs
cd ..
```

#### Deep Feature Fusion (Requires PyTorch, GPU recommended)
```bash
cd 04_Deep_Feature_Fusion
python deep_feature_fusion.py --rgb "..\..\Segment fusion\rgb3.jpg" --ir "..\..\Segment fusion\ir3.jpg" --output_dir outputs --no_gpu
cd ..
```

### Step 3: Compare All Approaches

Run all fusion methods and create a comparison grid:
```bash
python compare_approaches.py --rgb "..\Segment fusion\rgb3.jpg" --ir "..\Segment fusion\ir3.jpg" --output comparison_result.png
```

This creates a single image showing all fusion results side-by-side.

### Step 4: Batch Processing

Process an entire dataset with one approach:

#### Example: LLVIP Dataset with Edge Fusion
```bash
cd 01_Edge_Feature_Fusion
python edge_feature_fusion.py --rgb_dir "..\..\Dataset\LLVIP\LLVIP\visible" --ir_dir "..\..\Dataset\LLVIP\LLVIP\infrared" --output_dir outputs_llvip
```

#### Process with All Approaches
```bash
python batch_process_all.py --rgb_dir "..\Dataset\LLVIP\LLVIP\visible" --ir_dir "..\Dataset\LLVIP\LLVIP\infrared" --output_dir batch_outputs_llvip
```

### Step 5: Check Results

Results are saved in the `outputs/` folder of each approach:
```
Feature_Fusion/
├── 01_Edge_Feature_Fusion/
│   └── outputs/
│       ├── image001_fused.png
│       ├── image002_fused.png
│       └── fusion_metadata.json
├── 02_Segment_Feature_Fusion/
│   └── outputs/
│       └── ...
```

---

## Available Datasets in Your Project

Based on your folder structure, you have these datasets:

### 1. LLVIP (Low-Light Visible-Infrared Paired)
```
Location: Dataset/LLVIP/LLVIP/
├── visible/     (RGB images)
├── infrared/    (IR images)
└── Annotations/ (XML annotations)
```

**Usage**:
```bash
python edge_feature_fusion.py --rgb_dir "../../Dataset/LLVIP/LLVIP/visible" --ir_dir "../../Dataset/LLVIP/LLVIP/infrared"
```

### 2. FLIR Aligned
```
Location: Dataset/FLIR-align/
├── RGB/         (RGB images)
└── IR/          (IR images)
```

**Usage**:
```bash
python edge_feature_fusion.py --rgb_dir "../../Dataset/FLIR-align/RGB" --ir_dir "../../Dataset/FLIR-align/IR"
```

### 3. MFAD (Already in CFT folder)
```
Location: project/CFT/MFAD/
├── visible/
├── infrared/
└── labels/
```

**Usage**:
```bash
cd 01_Edge_Feature_Fusion
python edge_feature_fusion.py --rgb_dir "../CFT/MFAD/visible/train" --ir_dir "../CFT/MFAD/infrared/train"
```

---

## Understanding the Output

### Fused Images
- Filename format: `{original_name}_fused.png`
- RGB color with enhanced IR information
- Enhanced edges and thermal signatures

### Metadata JSON
Each approach saves a `fusion_metadata.json` with:
- Processing parameters
- Feature statistics (edges, keypoints, etc.)
- Fusion weights used
- Timestamp

Example:
```json
{
  "filename": "image001",
  "rgb_edge_strength": 0.234,
  "ir_edge_strength": 0.456,
  "avg_ir_weight": 0.678,
  "timestamp": "2025-12-31T12:00:00"
}
```

---

## Troubleshooting

### "Module not found" errors
**Solution**: Install requirements
```bash
pip install -r requirements.txt
```

### PyTorch not available
**For CPU only**:
```bash
pip install torch torchvision --index-url https://download.pytorch.org/whl/cpu
```

**For GPU (CUDA 11.8)**:
```bash
pip install torch torchvision --index-url https://download.pytorch.org/whl/cu118
```

### Out of memory errors
- Use `--no_gpu` flag for CPU processing
- Process smaller batches
- Reduce image resolution before fusion

### Images don't align
- Ensure RGB and IR images have matching filenames
- Images are automatically resized to match dimensions
- For better results, pre-align using FLIR alignment tools

---

## Parameter Tuning

### Edge Feature Fusion
```bash
python edge_feature_fusion.py \
  --rgb image.jpg \
  --ir image_ir.jpg \
  --edge_weight 0.7        # Higher = more IR (0-1)
  --color_preserve 0.6     # Higher = more RGB color (0-1)
```

### Segment Feature Fusion
```bash
python segment_feature_fusion.py \
  --rgb image.jpg \
  --ir image_ir.jpg \
  --object_weight 0.8      # IR weight for objects (0-1)
  --background_weight 0.3  # IR weight for background (0-1)
```

### SIFT Feature Fusion
```bash
python sift_feature_fusion.py \
  --rgb image.jpg \
  --ir image_ir.jpg \
  --nfeatures 500          # Number of SIFT keypoints
  --feature_weight 0.75    # Feature influence (0-1)
```

### Deep Feature Fusion
```bash
python deep_feature_fusion.py \
  --rgb image.jpg \
  --ir image_ir.jpg \
  --fusion_weight 0.7      # Overall IR contribution (0-1)
  --no_attention           # Disable attention (faster)
```

---

## Integration with Object Detection

### Step 1: Fuse Your Dataset
```bash
python batch_process_all.py --rgb_dir train/rgb --ir_dir train/ir --output_dir fused_train
```

### Step 2: Train Detector on Fused Images
Use any object detection framework:
- **YOLO**: Train on fused images
- **Faster R-CNN**: Fine-tune on fused dataset
- **RetinaNet**: Use fused as input

### Step 3: Compare Performance
Train separate models on:
1. RGB only (baseline)
2. IR only (thermal baseline)
3. Each fusion approach

Compare mAP (mean Average Precision) to find the best fusion method for your task.

---

## Best Practices

1. **Start Simple**: Begin with Edge Fusion (fastest, no dependencies)
2. **Test on Samples**: Use compare_approaches.py on a few images first
3. **GPU for Deep**: Use GPU for Segment and Deep approaches
4. **Preserve Originals**: Keep original RGB and IR for comparison
5. **Check Metadata**: Review JSON files to understand fusion behavior
6. **Iterate**: Adjust parameters based on visual inspection

---

## Next Steps

1. ✓ **Install dependencies** (requirements.txt)
2. ✓ **Test single image** with each approach
3. ✓ **Compare results** visually (compare_approaches.py)
4. ✓ **Choose best approach** for your use case
5. ✓ **Batch process dataset**
6. ⏭ **Train object detector** on fused images
7. ⏭ **Evaluate detection performance**
8. ⏭ **Fine-tune fusion parameters** based on results

---

## Support

For detailed information on each approach:
- Edge: See `01_Edge_Feature_Fusion/README.md`
- Segment: See `02_Segment_Feature_Fusion/README.md`
- SIFT: See `03_SIFT_Feature_Fusion/README.md`
- Deep: See `04_Deep_Feature_Fusion/README.md`

For help with any script:
```bash
python script_name.py --help
```

---

**Happy Fusing! 🚀**
