"""
Compare Multiple Fusion Approaches

Runs all four fusion approaches on the same image pair and saves side-by-side comparison.

Usage:
    python compare_approaches.py --rgb path/to/rgb.jpg --ir path/to/ir.jpg
"""

import argparse
from pathlib import Path
import sys
import numpy as np
from PIL import Image
import cv2

# Add approach directories to path
current_dir = Path(__file__).parent
sys.path.insert(0, str(current_dir / '01_Edge_Feature_Fusion'))
sys.path.insert(0, str(current_dir / '02_Segment_Feature_Fusion'))
sys.path.insert(0, str(current_dir / '03_SIFT_Feature_Fusion'))
sys.path.insert(0, str(current_dir / '04_Deep_Feature_Fusion'))

try:
    from edge_feature_fusion import EdgeFeatureFusion
    EDGE_AVAILABLE = True
except:
    EDGE_AVAILABLE = False
    print("Warning: Edge fusion not available")

try:
    from segment_feature_fusion import SegmentFeatureFusion
    SEGMENT_AVAILABLE = True
except:
    SEGMENT_AVAILABLE = False
    print("Warning: Segment fusion not available")

try:
    from sift_feature_fusion import SIFTFeatureFusion
    SIFT_AVAILABLE = True
except:
    SIFT_AVAILABLE = False
    print("Warning: SIFT fusion not available")

try:
    from deep_feature_fusion import DeepFeatureFusion
    DEEP_AVAILABLE = True
except:
    DEEP_AVAILABLE = False
    print("Warning: Deep fusion not available")


def load_image_pair(rgb_path: Path, ir_path: Path):
    """Load and resize image pair."""
    rgb = np.array(Image.open(rgb_path).convert('RGB'))
    ir = np.array(Image.open(ir_path).convert('L'))
    
    # Resize to match
    if rgb.shape[:2] != ir.shape[:2]:
        h, w = min(rgb.shape[0], ir.shape[0]), min(rgb.shape[1], ir.shape[1])
        rgb = cv2.resize(rgb, (w, h))
        ir = cv2.resize(ir, (w, h))
    
    return rgb, ir


def add_label(image: np.ndarray, text: str) -> np.ndarray:
    """Add text label to image."""
    labeled = image.copy()
    cv2.putText(labeled, text, (10, 30), cv2.FONT_HERSHEY_SIMPLEX, 
                1, (255, 255, 255), 2, cv2.LINE_AA)
    cv2.putText(labeled, text, (10, 30), cv2.FONT_HERSHEY_SIMPLEX,
                1, (0, 0, 0), 1, cv2.LINE_AA)
    return labeled


def create_comparison_grid(images_dict: dict, rgb: np.ndarray, ir: np.ndarray) -> np.ndarray:
    """Create comparison grid of all fusion results."""
    # Prepare IR as RGB
    ir_rgb = cv2.cvtColor(ir, cv2.COLOR_GRAY2RGB)
    
    # Add labels
    labeled_images = {
        'RGB': add_label(rgb, 'RGB Original'),
        'IR': add_label(ir_rgb, 'IR Original')
    }
    
    for name, img in images_dict.items():
        labeled_images[name] = add_label(img, name)
    
    # Create grid (2 rows, 3 columns)
    row1 = []
    row2 = []
    
    # Row 1: RGB, IR, Edge
    row1.append(labeled_images['RGB'])
    row1.append(labeled_images['IR'])
    if 'Edge Fusion' in labeled_images:
        row1.append(labeled_images['Edge Fusion'])
    
    # Row 2: Segment, SIFT, Deep
    if 'Segment Fusion' in labeled_images:
        row2.append(labeled_images['Segment Fusion'])
    if 'SIFT Fusion' in labeled_images:
        row2.append(labeled_images['SIFT Fusion'])
    if 'Deep Fusion' in labeled_images:
        row2.append(labeled_images['Deep Fusion'])
    
    # Ensure rows have same number of images
    while len(row2) < len(row1):
        row2.append(np.zeros_like(row1[0]))
    
    # Stack rows
    if row1:
        top_row = np.hstack(row1)
    else:
        top_row = None
    
    if row2:
        bottom_row = np.hstack(row2)
    else:
        bottom_row = None
    
    if top_row is not None and bottom_row is not None:
        grid = np.vstack([top_row, bottom_row])
    elif top_row is not None:
        grid = top_row
    else:
        grid = bottom_row
    
    return grid


def main():
    parser = argparse.ArgumentParser(description='Compare Fusion Approaches')
    parser.add_argument('--rgb', type=str, required=True, help='Path to RGB image')
    parser.add_argument('--ir', type=str, required=True, help='Path to IR image')
    parser.add_argument('--output', type=str, default='comparison_result.png', help='Output filename')
    
    args = parser.parse_args()
    
    rgb_path = Path(args.rgb)
    ir_path = Path(args.ir)
    output_path = Path(args.output)
    
    print(f"Loading images: {rgb_path.name} + {ir_path.name}")
    rgb, ir = load_image_pair(rgb_path, ir_path)
    
    fused_images = {}
    
    # Edge Feature Fusion
    if EDGE_AVAILABLE:
        print("\n[1/4] Running Edge Feature Fusion...")
        try:
            edge_fusion = EdgeFeatureFusion()
            fused, meta = edge_fusion.fuse_images(rgb, ir)
            fused_images['Edge Fusion'] = fused
            print(f"  ✓ Complete (RGB edge: {meta['rgb_edge_strength']:.3f}, IR edge: {meta['ir_edge_strength']:.3f})")
        except Exception as e:
            print(f"  ✗ Error: {e}")
    
    # Segment Feature Fusion
    if SEGMENT_AVAILABLE:
        print("\n[2/4] Running Segment Feature Fusion...")
        try:
            segment_fusion = SegmentFeatureFusion(use_gpu=False)  # Use CPU for compatibility
            fused, meta = segment_fusion.fuse_images(rgb, ir)
            fused_images['Segment Fusion'] = fused
            print(f"  ✓ Complete (Objects detected: {meta['segmentation']['num_objects']})")
        except Exception as e:
            print(f"  ✗ Error: {e}")
    
    # SIFT Feature Fusion
    if SIFT_AVAILABLE:
        print("\n[3/4] Running SIFT Feature Fusion...")
        try:
            sift_fusion = SIFTFeatureFusion()
            fused, meta = sift_fusion.fuse_images(rgb, ir)
            fused_images['SIFT Fusion'] = fused
            print(f"  ✓ Complete (RGB keypoints: {meta['rgb_keypoints']}, IR keypoints: {meta['ir_keypoints']})")
        except Exception as e:
            print(f"  ✗ Error: {e}")
    
    # Deep Feature Fusion
    if DEEP_AVAILABLE:
        print("\n[4/4] Running Deep Feature Fusion...")
        try:
            deep_fusion = DeepFeatureFusion(use_gpu=False)  # Use CPU for compatibility
            fused, meta = deep_fusion.fuse_images(rgb, ir)
            fused_images['Deep Fusion'] = fused
            print(f"  ✓ Complete (Avg IR weight: {meta['avg_ir_weight']:.3f})")
        except Exception as e:
            print(f"  ✗ Error: {e}")
    
    # Create comparison grid
    if fused_images:
        print("\nCreating comparison grid...")
        grid = create_comparison_grid(fused_images, rgb, ir)
        
        # Save result
        Image.fromarray(grid).save(output_path)
        print(f"\n✓ Comparison saved to: {output_path}")
        print(f"  Approaches compared: {len(fused_images)}")
    else:
        print("\n✗ No fusion approaches available. Please check installation.")


if __name__ == '__main__':
    main()
