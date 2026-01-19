"""
Batch Process All Fusion Approaches

Runs all available fusion approaches on a batch of RGB-IR image pairs.

Usage:
    python batch_process_all.py --rgb_dir path/to/rgb --ir_dir path/to/ir --output_dir outputs
"""

import argparse
from pathlib import Path
import sys
import time
from datetime import datetime

# Add approach directories to path
current_dir = Path(__file__).parent
sys.path.insert(0, str(current_dir / '01_Edge_Feature_Fusion'))
sys.path.insert(0, str(current_dir / '02_Segment_Feature_Fusion'))
sys.path.insert(0, str(current_dir / '03_SIFT_Feature_Fusion'))
sys.path.insert(0, str(current_dir / '04_Deep_Feature_Fusion'))

try:
    from edge_feature_fusion import process_batch as edge_process
    EDGE_AVAILABLE = True
except:
    EDGE_AVAILABLE = False

try:
    from segment_feature_fusion import process_batch as segment_process
    SEGMENT_AVAILABLE = True
except:
    SEGMENT_AVAILABLE = False

try:
    from sift_feature_fusion import process_batch as sift_process
    SIFT_AVAILABLE = True
except:
    SIFT_AVAILABLE = False

try:
    from deep_feature_fusion import process_batch as deep_process
    DEEP_AVAILABLE = True
except:
    DEEP_AVAILABLE = False


def main():
    parser = argparse.ArgumentParser(description='Batch Process All Fusion Approaches')
    parser.add_argument('--rgb_dir', type=str, required=True, help='Directory containing RGB images')
    parser.add_argument('--ir_dir', type=str, required=True, help='Directory containing IR images')
    parser.add_argument('--output_dir', type=str, default='batch_outputs', help='Base output directory')
    parser.add_argument('--approaches', type=str, default='all', 
                       help='Comma-separated list: edge,segment,sift,deep or "all"')
    
    args = parser.parse_args()
    
    rgb_dir = Path(args.rgb_dir)
    ir_dir = Path(args.ir_dir)
    output_base = Path(args.output_dir)
    
    if not rgb_dir.exists():
        print(f"Error: RGB directory not found: {rgb_dir}")
        return
    
    if not ir_dir.exists():
        print(f"Error: IR directory not found: {ir_dir}")
        return
    
    output_base.mkdir(parents=True, exist_ok=True)
    
    # Determine which approaches to run
    if args.approaches.lower() == 'all':
        approaches = ['edge', 'segment', 'sift', 'deep']
    else:
        approaches = [a.strip().lower() for a in args.approaches.split(',')]
    
    print("="*70)
    print("BATCH PROCESSING - RGB-IR FUSION")
    print("="*70)
    print(f"RGB Directory: {rgb_dir}")
    print(f"IR Directory: {ir_dir}")
    print(f"Output Base: {output_base}")
    print(f"Timestamp: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}")
    print("="*70)
    
    results = []
    
    # Edge Feature Fusion
    if 'edge' in approaches and EDGE_AVAILABLE:
        print("\n" + "="*70)
        print("[1] EDGE FEATURE FUSION")
        print("="*70)
        output_dir = output_base / '01_edge_fusion'
        start_time = time.time()
        try:
            edge_process(rgb_dir, ir_dir, output_dir)
            elapsed = time.time() - start_time
            results.append(('Edge Fusion', 'Success', elapsed))
            print(f"✓ Completed in {elapsed:.1f}s")
        except Exception as e:
            elapsed = time.time() - start_time
            results.append(('Edge Fusion', f'Failed: {e}', elapsed))
            print(f"✗ Failed: {e}")
    
    # Segment Feature Fusion
    if 'segment' in approaches and SEGMENT_AVAILABLE:
        print("\n" + "="*70)
        print("[2] SEGMENT FEATURE FUSION")
        print("="*70)
        output_dir = output_base / '02_segment_fusion'
        start_time = time.time()
        try:
            segment_process(rgb_dir, ir_dir, output_dir)
            elapsed = time.time() - start_time
            results.append(('Segment Fusion', 'Success', elapsed))
            print(f"✓ Completed in {elapsed:.1f}s")
        except Exception as e:
            elapsed = time.time() - start_time
            results.append(('Segment Fusion', f'Failed: {e}', elapsed))
            print(f"✗ Failed: {e}")
    
    # SIFT Feature Fusion
    if 'sift' in approaches and SIFT_AVAILABLE:
        print("\n" + "="*70)
        print("[3] SIFT FEATURE FUSION")
        print("="*70)
        output_dir = output_base / '03_sift_fusion'
        start_time = time.time()
        try:
            sift_process(rgb_dir, ir_dir, output_dir)
            elapsed = time.time() - start_time
            results.append(('SIFT Fusion', 'Success', elapsed))
            print(f"✓ Completed in {elapsed:.1f}s")
        except Exception as e:
            elapsed = time.time() - start_time
            results.append(('SIFT Fusion', f'Failed: {e}', elapsed))
            print(f"✗ Failed: {e}")
    
    # Deep Feature Fusion
    if 'deep' in approaches and DEEP_AVAILABLE:
        print("\n" + "="*70)
        print("[4] DEEP FEATURE FUSION")
        print("="*70)
        output_dir = output_base / '04_deep_fusion'
        start_time = time.time()
        try:
            deep_process(rgb_dir, ir_dir, output_dir)
            elapsed = time.time() - start_time
            results.append(('Deep Fusion', 'Success', elapsed))
            print(f"✓ Completed in {elapsed:.1f}s")
        except Exception as e:
            elapsed = time.time() - start_time
            results.append(('Deep Fusion', f'Failed: {e}', elapsed))
            print(f"✗ Failed: {e}")
    
    # Summary
    print("\n" + "="*70)
    print("SUMMARY")
    print("="*70)
    for approach, status, elapsed in results:
        status_symbol = "✓" if status == "Success" else "✗"
        print(f"{status_symbol} {approach:20s} {status:20s} ({elapsed:.1f}s)")
    
    total_time = sum(r[2] for r in results)
    success_count = sum(1 for r in results if r[1] == 'Success')
    print("="*70)
    print(f"Total Time: {total_time:.1f}s")
    print(f"Success Rate: {success_count}/{len(results)}")
    print(f"Output Directory: {output_base}")
    print("="*70)


if __name__ == '__main__':
    main()
