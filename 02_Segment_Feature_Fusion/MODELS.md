# CNN Model Guide - Segment Feature Fusion

This guide shows how to run segment fusion with different CNN models for optimal results.

---

## 🎯 Available Models

### 1. **DeepLabV3-ResNet101** (Best Quality) ⭐ RECOMMENDED
- **Accuracy**: ★★★★★
- **Speed**: ★★☆☆☆
- **Memory**: ~250MB
- **Best for**: Final production, maximum accuracy

```powershell
python .\segment_feature_fusion.py --rgb rgb2.jpg --ir ir2.jpg --model deeplabv3_resnet101
```

---

### 2. **DeepLabV3-ResNet50** (Balanced)
- **Accuracy**: ★★★★☆
- **Speed**: ★★★☆☆
- **Memory**: ~180MB
- **Best for**: Good balance of speed and quality

```powershell
python .\segment_feature_fusion.py --rgb rgb2.jpg --ir ir2.jpg --model deeplabv3_resnet50
```

---

### 3. **FCN-ResNet101** (Dense Prediction)
- **Accuracy**: ★★★★☆
- **Speed**: ★★★☆☆
- **Memory**: ~200MB
- **Best for**: Dense segmentation, fine details

```powershell
python .\segment_feature_fusion.py --rgb rgb2.jpg --ir ir2.jpg --model fcn_resnet101
```

---

### 4. **FCN-ResNet50** (Fast)
- **Accuracy**: ★★★☆☆
- **Speed**: ★★★★☆
- **Memory**: ~120MB
- **Best for**: Quick processing with decent quality

```powershell
python .\segment_feature_fusion.py --rgb rgb2.jpg --ir ir2.jpg --model fcn_resnet50
```

---

### 5. **DeepLabV3-MobileNetV3** (Fastest)
- **Accuracy**: ★★★☆☆
- **Speed**: ★★★★★
- **Memory**: ~50MB
- **Best for**: Real-time applications, limited resources

```powershell
python .\segment_feature_fusion.py --rgb rgb2.jpg --ir ir2.jpg --model deeplabv3_mobilenet
```

---

## 🚀 Fast Mode (No GPU Needed)

Use optimized fallback without deep learning (10x faster):

```powershell
python .\segment_feature_fusion.py --rgb rgb2.jpg --ir ir2.jpg --fast
```

---

## 📊 Batch Processing with Different Models

Process entire dataset with specific model:

```powershell
# Best quality for dataset
python .\segment_feature_fusion.py --rgb_dir path\to\rgb --ir_dir path\to\ir --model deeplabv3_resnet101

# Fast processing for large datasets
python .\segment_feature_fusion.py --rgb_dir path\to\rgb --ir_dir path\to\ir --model fcn_resnet50
```

---

## 🎨 Additional Options

### Adjust Fusion Weights
```powershell
# More IR contribution for objects (default 0.9)
python .\segment_feature_fusion.py --rgb rgb2.jpg --ir ir2.jpg --model deeplabv3_resnet101 --object_weight 0.95

# Less IR in background (default 0.2)
python .\segment_feature_fusion.py --rgb rgb2.jpg --ir ir2.jpg --model deeplabv3_resnet101 --background_weight 0.1
```

### Disable GPU (Use CPU)
```powershell
python .\segment_feature_fusion.py --rgb rgb2.jpg --ir ir2.jpg --model deeplabv3_resnet101 --no_gpu
```

### Custom Output Directory
```powershell
python .\segment_feature_fusion.py --rgb rgb2.jpg --ir ir2.jpg --model deeplabv3_resnet101 --output_dir my_results
```

---

## 💡 Model Selection Guide

| Use Case | Recommended Model | Command |
|----------|------------------|---------|
| **Object Detection** | DeepLabV3-ResNet101 | `--model deeplabv3_resnet101` |
| **Real-time Processing** | DeepLabV3-MobileNet | `--model deeplabv3_mobilenet` |
| **Batch Processing** | FCN-ResNet50 | `--model fcn_resnet50` |
| **Fine Details** | FCN-ResNet101 | `--model fcn_resnet101` |
| **No GPU Available** | Fast Mode | `--fast` |
| **Maximum Speed** | Fast Mode | `--fast` |

---

## 🔬 Testing Multiple Models (Comparison)

Test all your image pairs with different models:

```powershell
# Test DeepLabV3-ResNet101 (Best)
python .\segment_feature_fusion.py --rgb rgb2.jpg --ir ir2.jpg --model deeplabv3_resnet101
python .\segment_feature_fusion.py --rgb rgb3.jpg --ir ir3.jpg --model deeplabv3_resnet101
python .\segment_feature_fusion.py --rgb rgb5.jpg --ir ir5.jpg --model deeplabv3_resnet101

# Test FCN-ResNet50 (Fast)
python .\segment_feature_fusion.py --rgb rgb2.jpg --ir ir2.jpg --model fcn_resnet50 --output_dir outputs_fcn
python .\segment_feature_fusion.py --rgb rgb3.jpg --ir ir3.jpg --model fcn_resnet50 --output_dir outputs_fcn
python .\segment_feature_fusion.py --rgb rgb5.jpg --ir ir5.jpg --model fcn_resnet50 --output_dir outputs_fcn

# Test Fast Mode
python .\segment_feature_fusion.py --rgb rgb2.jpg --ir ir2.jpg --fast --output_dir outputs_fast
```

---

## 📈 Performance Comparison

| Model | Speed (CPU) | Speed (GPU) | Quality | Objects Detected |
|-------|------------|-------------|---------|------------------|
| DeepLabV3-ResNet101 | ~30s | ~3s | ⭐⭐⭐⭐⭐ | High accuracy |
| DeepLabV3-ResNet50 | ~20s | ~2s | ⭐⭐⭐⭐ | Good |
| FCN-ResNet101 | ~25s | ~2.5s | ⭐⭐⭐⭐ | Dense details |
| FCN-ResNet50 | ~15s | ~1.5s | ⭐⭐⭐ | Fast & decent |
| DeepLabV3-MobileNet | ~10s | ~1s | ⭐⭐⭐ | Fast |
| Fast Mode (fallback) | ~2s | ~2s | ⭐⭐ | Very fast |

*Times are approximate for 640x480 image*

---

## 🎯 Quick Start Examples

### Example 1: Best Quality Results
```powershell
cd "g:\DRDO project\project\Feature_Fusion\02_Segment_Feature_Fusion"
python .\segment_feature_fusion.py --rgb rgb2.jpg --ir ir2.jpg --model deeplabv3_resnet101
```

### Example 2: Fast Processing
```powershell
python .\segment_feature_fusion.py --rgb rgb3.jpg --ir ir3.jpg --model fcn_resnet50
```

### Example 3: Batch with Custom Settings
```powershell
python .\segment_feature_fusion.py --rgb_dir .\ --ir_dir .\ --model deeplabv3_resnet101 --object_weight 0.95 --background_weight 0.15
```

---

## 📝 Output Files

Each run generates:
- `outputs/rgbX_fused.png` - Final fused image
- `segmentation_visualizations/rgbX_mask.png` - Binary segmentation mask
- `segmentation_visualizations/rgbX_mask_colored.png` - Colored mask
- `segmentation_visualizations/rgbX_rgb_with_mask.png` - RGB with overlay
- `segmentation_visualizations/rgbX_weight_map.png` - Fusion weight heatmap
- `segmentation_visualizations/rgbX_boundaries.png` - Object boundaries
- `segmentation_visualizations/rgbX_complete_visualization.png` - 3×3 grid

---

## 🐛 Troubleshooting

**Model download fails?**
- Ensure internet connection
- PyTorch will auto-download weights (~50-250MB)

**Out of memory?**
- Use smaller model: `--model deeplabv3_mobilenet`
- Or use fast mode: `--fast`
- Or disable GPU: `--no_gpu`

**Slow on CPU?**
- Use `--fast` mode for 10x speedup
- Or install CUDA for GPU acceleration

---

## 🏆 Recommended Workflow

1. **Start with best quality:**
   ```powershell
   python .\segment_feature_fusion.py --rgb rgb2.jpg --ir ir2.jpg --model deeplabv3_resnet101
   ```

2. **If too slow, try balanced:**
   ```powershell
   python .\segment_feature_fusion.py --rgb rgb2.jpg --ir ir2.jpg --model fcn_resnet50
   ```

3. **For production/batch, choose based on results**

4. **Check visualizations** in `segmentation_visualizations/` folder

5. **Use fused images** in your object detection pipeline
