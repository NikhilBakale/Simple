"""
Model Comparison Script for Segment Feature Fusion

Compares different segmentation models (DeepLabV3, YOLOv8, etc.) on the same images
and generates a performance comparison report.

Usage:
    python compare_models.py --rgb rgb1.jpg --ir ir1.jpg
    python compare_models.py --rgb_dir path/to/rgb --ir_dir path/to/ir
"""

import argparse
from pathlib import Path
import json
import time
from datetime import datetime
from segment_feature_fusion_fast import SegmentFeatureFusionFast
import numpy as np
from PIL import Image


def compare_single(rgb_path: Path, ir_path: Path, output_dir: Path):
    """Compare different models on a single image pair."""
    output_dir.mkdir(parents=True, exist_ok=True)
    
    print("="*70)
    print("SEGMENTATION MODEL COMPARISON")
    print("="*70)
    print(f"Input: {rgb_path.name} + {ir_path.name}\n")
    
    # Models to compare
    models_to_test = [
        ('yolov8x', 'YOLOv8-X (Extra Large)'),
        ('yolov8l', 'YOLOv8-L (Large)'),
        ('yolov8m', 'YOLOv8-M (Medium)'),
        ('deeplabv3_resnet101', 'DeepLabV3-ResNet101 (Best Quality)'),
        ('deeplabv3_resnet50', 'DeepLabV3-ResNet50 (Balanced)'),
        ('deeplabv3_mobilenet', 'DeepLabV3-MobileNet (Fast)'),
    ]
    
    config = {
        'seg_threshold': 0.5,
        'object_weight': 0.9,
        'background_weight': 0.2,
        'blur_kernel': 11,
        'use_clahe': True,
        'edge_enhance': True,
        'use_fast_mode': False,
        'use_gpu': True,
        'use_compile': False
    }
    
    results = []
    
    for model_name, model_desc in models_to_test:
        print(f"\n{'='*70}")
        print(f"Testing: {model_desc}")
        print(f"{'='*70}")
        
        try:
            config['model_name'] = model_name
            fusion = SegmentFeatureFusionFast(config, use_gpu=True, use_fast_mode=False, 
                                             model_name=model_name, use_compile=False)
            
            # Load images
            rgb, ir = fusion.load_image_pair(rgb_path, ir_path)
            
            # Run fusion with timing
            start = time.time()
            fused, proc_time = fusion.fuse_images(rgb, ir)
            total_time = time.time() - start
            
            # Save output
            output_path = output_dir / f"{rgb_path.stem}_{model_name}_fused.png"
            Image.fromarray(fused).save(output_path)
            
            result = {
                'model_name': model_name,
                'model_description': model_desc,
                'processing_time': proc_time,
                'total_time': total_time,
                'output_file': str(output_path.name),
                'success': True
            }
            
            print(f"✓ Success!")
            print(f"  Processing time: {proc_time:.3f}s")
            print(f"  Output: {output_path.name}")
            
        except Exception as e:
            result = {
                'model_name': model_name,
                'model_description': model_desc,
                'error': str(e),
                'success': False
            }
            print(f"✗ Failed: {e}")
        
        results.append(result)
    
    # Generate comparison report
    print(f"\n{'='*70}")
    print("COMPARISON SUMMARY")
    print(f"{'='*70}\n")
    
    successful = [r for r in results if r['success']]
    
    if successful:
        # Sort by processing time
        successful.sort(key=lambda x: x['processing_time'])
        
        print("Ranking (fastest to slowest):")
        print(f"{'Rank':<6}{'Model':<40}{'Time (s)':<12}{'Speedup'}")
        print("-" * 70)
        
        baseline_time = successful[0]['processing_time']
        
        for i, r in enumerate(successful, 1):
            speedup = baseline_time / r['processing_time']
            print(f"{i:<6}{r['model_description']:<40}{r['processing_time']:<12.3f}{speedup:.2f}x")
        
        print(f"\n🏆 Fastest: {successful[0]['model_description']} ({successful[0]['processing_time']:.3f}s)")
        
        # Calculate relative speeds
        if len(successful) > 1:
            slowest = successful[-1]
            fastest = successful[0]
            speedup = slowest['processing_time'] / fastest['processing_time']
            print(f"⚡ {fastest['model_description']} is {speedup:.1f}x faster than {slowest['model_description']}")
    
    # Save detailed results
    report_path = output_dir / f"comparison_report_{datetime.now().strftime('%Y%m%d_%H%M%S')}.json"
    with open(report_path, 'w') as f:
        json.dump({
            'timestamp': datetime.now().isoformat(),
            'input_images': {
                'rgb': str(rgb_path),
                'ir': str(ir_path)
            },
            'results': results
        }, f, indent=2)
    
    print(f"\n📊 Detailed report saved to: {report_path.name}")
    print(f"📁 All outputs saved to: {output_dir}")


def compare_batch(rgb_dir: Path, ir_dir: Path, output_dir: Path):
    """Compare models on batch of images."""
    output_dir.mkdir(parents=True, exist_ok=True)
    
    rgb_files = sorted(rgb_dir.glob('*.jpg')) + sorted(rgb_dir.glob('*.png'))
    ir_files = sorted(ir_dir.glob('*.jpg')) + sorted(ir_dir.glob('*.png'))
    
    rgb_dict = {f.stem: f for f in rgb_files}
    ir_dict = {f.stem: f for f in ir_files}
    
    common_names = set(rgb_dict.keys()) & set(ir_dict.keys())
    
    print(f"Found {len(common_names)} matching RGB-IR pairs")
    print("Testing first pair for comparison...\n")
    
    if common_names:
        first_name = sorted(common_names)[0]
        compare_single(rgb_dict[first_name], ir_dict[first_name], output_dir)


def main():
    parser = argparse.ArgumentParser(description='Compare Segmentation Models')
    parser.add_argument('--rgb', type=str, help='Path to single RGB image')
    parser.add_argument('--ir', type=str, help='Path to single IR image')
    parser.add_argument('--rgb_dir', type=str, help='Directory containing RGB images')
    parser.add_argument('--ir_dir', type=str, help='Directory containing IR images')
    parser.add_argument('--output_dir', type=str, default='comparison_results', 
                       help='Output directory')
    
    args = parser.parse_args()
    
    output_dir = Path(args.output_dir)
    
    if args.rgb and args.ir:
        compare_single(Path(args.rgb), Path(args.ir), output_dir)
    elif args.rgb_dir and args.ir_dir:
        compare_batch(Path(args.rgb_dir), Path(args.ir_dir), output_dir)
    else:
        print("Error: Provide either --rgb and --ir for single image, or --rgb_dir and --ir_dir for batch")
        parser.print_help()


if __name__ == '__main__':
    main()
