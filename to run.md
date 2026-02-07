# Edge Fusion (Fast Version)
cd 01_Edge_Feature_Fusion

# Single image
python edge_feature_fusion_fast.py --rgb path/to/rgb.jpg --ir path/to/ir.jpg

# Batch processing
python edge_feature_fusion_fast.py --rgb_dir path/to/rgb_folder --ir_dir path/to/ir_folder


# Segment Fusion (Fast Version)
cd 02_Segment_Feature_Fusion

# Single image with GPU
python segment_feature_fusion_fast.py --rgb rgb1.jpg --ir ir1.jpg

# Batch processing
python segment_feature_fusion_fast.py --rgb_dir path/to/rgb_folder --ir_dir path/to/ir_folder

# Fast mode (no deep learning, 10x faster)
python segment_feature_fusion_fast.py --rgb_dir path/to/rgb_folder --ir_dir path/to/ir_folder --fast

# Different models - YOLOv8 (FASTEST, 5-12x faster than DeepLab)
python segment_feature_fusion_fast.py --rgb rgb2.jpg --ir ir2.jpg --model yolov8l    # Best speed/quality balance
python segment_feature_fusion_fast.py --rgb rgb2.jpg --ir ir2.jpg --model yolov8x    # Highest quality
python segment_feature_fusion_fast.py --rgb rgb2.jpg --ir ir2.jpg --model yolov8m    # Medium

# Traditional deep learning models
python segment_feature_fusion_fast.py --rgb rgb2.jpg --ir ir2.jpg --model deeplabv3_mobilenet   # Fast
python segment_feature_fusion_fast.py --rgb rgb2.jpg --ir ir2.jpg --model deeplabv3_resnet50    # Balanced
python segment_feature_fusion_fast.py --rgb rgb2.jpg --ir ir2.jpg --model deeplabv3_resnet101   # Best quality (slowest)

# With torch.compile optimization (PyTorch 2.0+, extra 20-30% speedup)
python segment_feature_fusion_fast.py --rgb rgb2.jpg --ir ir2.jpg --model yolov8l --compile

# Compare all models
python compare_models.py --rgb rgb2.jpg --ir ir2.jpg

## Segment Fusion (WITH Visualizations)
# Single image with different models
python segment_feature_fusion.py --rgb rgb2.jpg --ir ir2.jpg --model yolov8l           # YOLOv8-Large (FAST)
python segment_feature_fusion.py --rgb rgb2.jpg --ir ir2.jpg --model deeplabv3_resnet50  # DeepLabV3

# Batch processing with visualizations
python segment_feature_fusion.py --rgb_dir path/to/rgb_folder --ir_dir path/to/ir_folder --model yolov8l

# All models work with visualizations too
python segment_feature_fusion.py --rgb rgb1.jpg --ir ir1.jpg --model yolov8x
python segment_feature_fusion.py --rgb rgb1.jpg --ir ir1.jpg --model yolov8m
python segment_feature_fusion.py --rgb rgb1.jpg --ir ir1.jpg --model deeplabv3_mobilenet

# With torch.compile for extra speed
python segment_feature_fusion.py --rgb rgb2.jpg --ir ir2.jpg --model yolov8l --compile

## Performance Comparison (RTX 4050)
YOLOv8-L (Large):           0.770s  ⚡ FASTEST - Best balance
YOLOv8-M (Medium):          0.800s  ⚡ Very fast
DeepLabV3-MobileNet:        1.110s  
YOLOv8-X (Extra Large):     1.170s  
DeepLabV3-ResNet50:         5.481s  
DeepLabV3-ResNet101:        9.817s  🐌 Slowest but highest quality

**Speed Improvement: YOLOv8-L is 12.8x faster than DeepLabV3-ResNet101!**


# SIFT Feature Fusion (Fast Version)
cd 03_SIFT_Feature_Fusion

# Single image with SIFT (best quality)
python sift_feature_fusion_fast.py --rgb rgb1.jpg --ir ir1.jpg

# Different detectors - AKAZE (FASTEST, recommended)
python sift_feature_fusion_fast.py --rgb rgb1.jpg --ir ir1.jpg --detector akaze

# Other detectors
python sift_feature_fusion_fast.py --rgb rgb1.jpg --ir ir1.jpg --detector orb      # Fast, binary descriptors
python sift_feature_fusion_fast.py --rgb rgb1.jpg --ir ir1.jpg --detector brisk    # Many features
python sift_feature_fusion_fast.py --rgb rgb1.jpg --ir ir1.jpg --detector sift     # Best quality

# Custom output path
python sift_feature_fusion_fast.py --rgb rgb1.jpg --ir ir1.jpg --detector akaze --output custom_output.jpg

# Compare all detectors
python compare_detectors.py

## SIFT Feature Fusion (WITH Visualizations)
# Single image with comprehensive visualizations
python sift_feature_fusion.py --rgb rgb1.jpg --ir ir1.jpg --detector sift

# Different detectors with visualizations
python sift_feature_fusion.py --rgb rgb1.jpg --ir ir1.jpg --detector akaze
python sift_feature_fusion.py --rgb rgb1.jpg --ir ir1.jpg --detector orb

# Custom output directory
python sift_feature_fusion.py --rgb rgb1.jpg --ir ir1.jpg --output-dir custom_outputs

## SIFT Detector Performance (1280x1024)
AKAZE:      0.932s  ⚡ FASTEST - Best balance (recommended)
ORB:        0.950s  ⚡ Very fast, binary descriptors
BRISK:      1.206s  Many features (18k+)
SIFT:       1.462s  Best quality, scale-invariant

**Recommendation: Use AKAZE for best speed-quality balance**


# Deep Feature Fusion (Fast Version)
cd 04_Deep_Feature_Fusion

# Single image with ResNet50 (balanced)
python deep_feature_fusion_fast.py --rgb rgb1.jpg --ir ir1.jpg

# Different models
python deep_feature_fusion_fast.py --rgb rgb1.jpg --ir ir1.jpg --model resnet50   # Balanced (default)
python deep_feature_fusion_fast.py --rgb rgb1.jpg --ir ir1.jpg --model resnet101  # Best quality
python deep_feature_fusion_fast.py --rgb rgb1.jpg --ir ir1.jpg --model vgg19      # Rich features

# With torch.compile optimization (PyTorch 2.0+, extra 20-30% speedup)
python deep_feature_fusion_fast.py --rgb rgb1.jpg --ir ir1.jpg --compile

# Custom fusion weight (0-1, default 0.6)
python deep_feature_fusion_fast.py --rgb rgb1.jpg --ir ir1.jpg --fusion_weight 0.7

## Deep Feature Fusion (WITH Visualizations)
# Single image with visualizations
python deep_feature_fusion.py --rgb rgb1.jpg --ir ir1.jpg

# Different models with visualizations
python deep_feature_fusion.py --rgb rgb1.jpg --ir ir1.jpg --model resnet101
python deep_feature_fusion.py --rgb rgb1.jpg --ir ir1.jpg --model vgg19

# Batch processing
python deep_feature_fusion.py --rgb_dir path/to/rgb_folder --ir_dir path/to/ir_folder

# With torch.compile for extra speed
python deep_feature_fusion.py --rgb rgb1.jpg --ir ir1.jpg --compile

## Deep Feature Performance (1280x1024, CPU)
ResNet50:       2.84s   ⚡ Balanced quality/speed (recommended)
ResNet101:      3.5s    Best quality (estimated)
VGG19:          3.2s    Rich features (estimated)

**Note: Add GPU for 5-10x faster inference**