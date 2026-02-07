"""
Compare SIFT Feature Detectors
Test all detector types (SIFT, ORB, AKAZE, BRISK) and compare performance
"""

import subprocess
import json
import time
from pathlib import Path

def run_fusion(rgb_path, ir_path, detector):
    """Run fusion with specified detector and return timing."""
    print(f"\n{'='*60}")
    print(f"Testing {detector.upper()} detector")
    print('='*60)
    
    cmd = [
        'python', 'sift_feature_fusion_fast.py',
        '--rgb', rgb_path,
        '--ir', ir_path,
        '--detector', detector
    ]
    
    start = time.time()
    result = subprocess.run(cmd, capture_output=True, text=True)
    elapsed = time.time() - start
    
    # Parse timing from output
    timing_data = {}
    if result.returncode == 0:
        for line in result.stdout.split('\n'):
            if 'TOTAL TIME:' in line:
                timing_data['total'] = float(line.split()[-1].replace('s', ''))
            elif 'Feature detection:' in line:
                timing_data['detection'] = float(line.split()[-1].replace('s', ''))
            elif 'Feature matching:' in line:
                timing_data['matching'] = float(line.split()[-1].replace('s', ''))
            elif 'RGB features:' in line:
                timing_data['rgb_features'] = int(line.split()[-1])
            elif 'IR features:' in line:
                timing_data['ir_features'] = int(line.split()[-1])
            elif 'Good matches:' in line:
                timing_data['good_matches'] = int(line.split()[-1])
    
    print(result.stdout)
    return timing_data

def main():
    # Test images
    rgb_path = 'rgb2.jpg'
    ir_path = 'ir2.jpg'
    
    detectors = ['sift', 'orb', 'akaze', 'brisk']
    results = {}
    
    print("="*60)
    print("SIFT FEATURE DETECTOR COMPARISON")
    print("="*60)
    print(f"Test images: {rgb_path} + {ir_path}")
    
    for detector in detectors:
        timing = run_fusion(rgb_path, ir_path, detector)
        results[detector] = timing
    
    # Create comparison report
    print("\n" + "="*60)
    print("COMPARISON REPORT")
    print("="*60)
    print(f"\n{'Detector':<10} {'Total':<8} {'Detect':<8} {'Match':<8} {'RGB Feat':<10} {'IR Feat':<10} {'Matches':<8}")
    print("-"*80)
    
    sorted_results = sorted(results.items(), key=lambda x: x[1].get('total', float('inf')))
    
    for detector, timing in sorted_results:
        total = timing.get('total', 0)
        detect = timing.get('detection', 0)
        match = timing.get('matching', 0)
        rgb_feat = timing.get('rgb_features', 0)
        ir_feat = timing.get('ir_features', 0)
        matches = timing.get('good_matches', 0)
        
        print(f"{detector.upper():<10} {total:<8.3f} {detect:<8.3f} {match:<8.3f} {rgb_feat:<10} {ir_feat:<10} {matches:<8}")
    
    # Speed comparison
    fastest_time = sorted_results[0][1].get('total', 0)
    print("\n" + "-"*60)
    print("Speed Comparison (relative to fastest):")
    print("-"*60)
    
    for detector, timing in sorted_results:
        total = timing.get('total', 0)
        if fastest_time > 0:
            speedup = total / fastest_time
            print(f"{detector.upper():<10} {speedup:.2f}x slower")
    
    # Save results
    output_file = Path('detector_comparison.json')
    with open(output_file, 'w') as f:
        json.dump({
            'test_images': {'rgb': rgb_path, 'ir': ir_path},
            'results': results,
            'ranking': [d for d, _ in sorted_results]
        }, f, indent=2)
    
    print(f"\n✓ Results saved to {output_file}")
    print("="*60)

if __name__ == '__main__':
    main()
