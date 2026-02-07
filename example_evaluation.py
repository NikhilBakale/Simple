"""
Quick Example: Generate Research Paper Outputs
===============================================

This script demonstrates how to use the enhanced evaluation script
to generate publication-ready outputs.
"""

import subprocess
from pathlib import Path

# Example paths (adjust these to your actual image locations)
EXAMPLES = [
    {
        'name': 'Example 1: Edge Fusion',
        'rgb': '01_Edge_Feature_Fusion/outputs_fast/rgb1_fusion.png',  # Replace with actual RGB
        'ir': '01_Edge_Feature_Fusion/outputs_fast/rgb1_fusion.png',   # Replace with actual IR
        'fused': '01_Edge_Feature_Fusion/outputs_fast/rgb1_fusion.png'  # Replace with fused
    },
    # Add more examples as needed
]

def find_sample_images():
    """Find some sample fused images from the project."""
    print("🔍 Looking for sample fusion outputs in the project...\n")
    
    # Check different output directories
    search_dirs = [
        '01_Edge_Feature_Fusion/outputs_fast',
        '02_Segment_Feature_Fusion/outputs_fast',
        '03_SIFT_Feature_Fusion/outputs_fast',
        '04_Deep_Feature_Fusion/outputs_fast'
    ]
    
    for dir_path in search_dirs:
        full_path = Path(dir_path)
        if full_path.exists():
            fusion_images = list(full_path.glob('*_fusion.png')) + list(full_path.glob('*_fusion.jpg'))
            if fusion_images:
                print(f"✓ Found fusion outputs in: {dir_path}")
                for img in fusion_images[:3]:  # Show first 3
                    print(f"  - {img.name}")
    
    print("\n" + "="*70)
    print("📊 HOW TO USE THE EVALUATION SCRIPT")
    print("="*70)
    
    print("""
1. SINGLE IMAGE EVALUATION (generates all paper outputs):
   
   python evaluate_fusion.py \\
       --rgb path/to/rgb_image.jpg \\
       --ir path/to/ir_image.jpg \\
       --fused path/to/fused_image.jpg

   This will create:
   ✓ Side-by-side comparison figure (PNG, 300 DPI)
   ✓ Metrics bar chart (PNG, 300 DPI)
   ✓ LaTeX table (.tex file - ready to use!)
   ✓ CSV table (import to Excel)
   ✓ JSON data file


2. BATCH EVALUATION (compare multiple images):
   
   python evaluate_fusion.py \\
       --rgb_dir folder_with_rgb_images/ \\
       --ir_dir folder_with_ir_images/ \\
       --fused_dir folder_with_fused_images/ \\
       --output_dir evaluation_results

   This will create ALL the above PLUS:
   ✓ Batch comparison bar charts
   ✓ Comprehensive heatmap
   ✓ Summary table (CSV)
   ✓ Batch results table (LaTeX)


3. EXAMPLE COMMAND FOR YOUR PROJECT:

   # Evaluate Edge Fusion results
   python evaluate_fusion.py \\
       --rgb_dir test_images/rgb/ \\
       --ir_dir test_images/ir/ \\
       --fused_dir 01_Edge_Feature_Fusion/outputs_fast/ \\
       --output_dir evaluation_results/edge_fusion


4. WHAT YOU GET FOR YOUR RESEARCH PAPER:

   📁 evaluation_outputs/
   ├── 📊 image_comparison.png      <- Figure 1: Visual comparison
   ├── 📊 image_metrics.png         <- Figure 2: Quantitative results  
   ├── 📋 image_table.tex           <- Table 1: Copy to LaTeX
   ├── 📋 image_table.csv           <- Table 1: For Excel/Word
   ├── 📊 batch_comparison_charts.png  <- Figure 3: Multi-image comparison
   ├── 📊 metrics_heatmap.png       <- Figure 4: Comprehensive heatmap
   └── 📋 batch_results_table.tex   <- Table 2: Batch results

   All images are 300 DPI - ready for publication!


5. TIPS FOR YOUR PAPER:

   ✓ Use comparison figures to show visual quality
   ✓ Use metrics charts for quantitative proof
   ✓ Use batch comparisons to show superiority
   ✓ Use heatmaps for comprehensive overview
   ✓ LaTeX tables are ready to copy-paste
   ✓ CSV tables can be formatted in Excel


6. KEY METRICS TO REPORT IN YOUR PAPER:

   Structural Quality:
   - SSIM (>0.7 = Good, >0.9 = Excellent)
   - PSNR (>25 dB = Good)
   
   Information Content:
   - Mutual Information (>2.0 = Good)
   - Entropy (Higher = More information)
   
   Edge Preservation:
   - Q^AB/F (>0.6 = Good, >0.8 = Excellent)
   - Spatial Frequency (Higher = More detail)
   
   Overall:
   - Overall Score (0-1, combines all metrics)
   - Quality Grade (A+, A, B, C, F)

""")
    
    print("="*70)
    print("\n📚 For detailed documentation, see: EVALUATION_GUIDE.md")
    print("\n✨ Ready to generate publication-quality outputs!\n")

if __name__ == '__main__':
    find_sample_images()
