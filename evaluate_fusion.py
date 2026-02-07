"""
RGB-IR Image Fusion Evaluation Script

Evaluates fusion quality using multiple metrics:
- Structural quality (SSIM, PSNR)
- Information content (MI, Entropy)
- Edge preservation (Q^AB/F)
- Visual quality (SF, SD, AG)
- Performance (time, memory)

Usage:
    python evaluate_fusion.py --rgb rgb1.jpg --ir ir1.jpg --fused fused.jpg
    python evaluate_fusion.py --rgb_dir rgb_folder --ir_dir ir_folder --fused_dir fused_folder
"""

import argparse
import cv2
import numpy as np
from pathlib import Path
from skimage.metrics import structural_similarity as ssim
from skimage.metrics import peak_signal_noise_ratio as psnr
import json
from datetime import datetime
import time
import matplotlib.pyplot as plt
import matplotlib
matplotlib.use('Agg')  # Use non-interactive backend
import seaborn as sns
import pandas as pd
from matplotlib.gridspec import GridSpec


class FusionEvaluator:
    """Complete evaluation suite for image fusion quality assessment."""
    
    def __init__(self, rgb, ir, fused):
        """
        Initialize evaluator with image triplet.
        
        Args:
            rgb: RGB source image
            ir: IR source image
            fused: Fused output image
        """
        self.rgb = rgb
        self.ir = ir
        self.fused = fused
        self.results = {}
    
    def evaluate_all(self):
        """Run all evaluation metrics."""
        print("\nRunning comprehensive evaluation...")
        
        # 1. Structural Quality
        print("  Computing structural quality metrics...")
        self.results['SSIM'] = self._calculate_ssim()
        self.results['PSNR_RGB'] = self._calculate_psnr(self.rgb)
        self.results['PSNR_IR'] = self._calculate_psnr(self.ir)
        
        # 2. Information Theory
        print("  Computing information theory metrics...")
        self.results['MI_RGB'] = self._mutual_information(self.rgb)
        self.results['MI_IR'] = self._mutual_information(self.ir)
        self.results['MI_Total'] = self.results['MI_RGB'] + self.results['MI_IR']
        self.results['Entropy_Fused'] = self._entropy(self.fused)
        self.results['Entropy_RGB'] = self._entropy(self.rgb)
        self.results['Entropy_IR'] = self._entropy(self.ir)
        
        # 3. Edge Preservation
        print("  Computing edge preservation...")
        self.results['Edge_Preservation_QAB'] = self._edge_preservation()
        self.results['Edge_Intensity_Fused'] = self._edge_intensity(self.fused)
        self.results['Edge_Intensity_RGB'] = self._edge_intensity(self.rgb)
        self.results['Edge_Intensity_IR'] = self._edge_intensity(self.ir)
        
        # 4. Visual Quality
        print("  Computing visual quality metrics...")
        self.results['Spatial_Freq_Fused'] = self._spatial_frequency(self.fused)
        self.results['Spatial_Freq_RGB'] = self._spatial_frequency(self.rgb)
        self.results['Spatial_Freq_IR'] = self._spatial_frequency(self.ir)
        self.results['Std_Dev_Fused'] = float(np.std(self.fused))
        self.results['Std_Dev_RGB'] = float(np.std(self.rgb))
        self.results['Std_Dev_IR'] = float(np.std(self.ir))
        self.results['Avg_Gradient_Fused'] = self._average_gradient(self.fused)
        self.results['Avg_Gradient_RGB'] = self._average_gradient(self.rgb)
        self.results['Avg_Gradient_IR'] = self._average_gradient(self.ir)
        
        # 5. Fusion Specific
        print("  Computing fusion-specific metrics...")
        self.results['Fusion_Factor'] = self._fusion_factor()
        self.results['Overall_Score'] = self._overall_score()
        
        print("  ✓ Evaluation complete!")
        return self.results
    
    def _calculate_ssim(self):
        """Calculate Structural Similarity Index."""
        if len(self.rgb.shape) == 3:
            return float(ssim(self.rgb, self.fused, multichannel=True, 
                            channel_axis=2, data_range=255))
        else:
            return float(ssim(self.rgb, self.fused, data_range=255))
    
    def _calculate_psnr(self, reference):
        """Calculate Peak Signal-to-Noise Ratio."""
        if reference.shape != self.fused.shape:
            # Convert if needed
            if len(reference.shape) == 2 and len(self.fused.shape) == 3:
                reference = cv2.cvtColor(reference, cv2.COLOR_GRAY2RGB)
            elif len(reference.shape) == 3 and len(self.fused.shape) == 2:
                reference = cv2.cvtColor(reference, cv2.COLOR_RGB2GRAY)
        return float(psnr(reference, self.fused, data_range=255))
    
    def _mutual_information(self, source):
        """Calculate Mutual Information between source and fused."""
        src_gray = cv2.cvtColor(source, cv2.COLOR_RGB2GRAY) if len(source.shape) == 3 else source
        fused_gray = cv2.cvtColor(self.fused, cv2.COLOR_RGB2GRAY) if len(self.fused.shape) == 3 else self.fused
        
        hist_2d, _, _ = np.histogram2d(src_gray.ravel(), fused_gray.ravel(), bins=256)
        pxy = hist_2d / float(np.sum(hist_2d))
        px = np.sum(pxy, axis=1)
        py = np.sum(pxy, axis=0)
        px_py = px[:, None] * py[None, :]
        
        nzs = pxy > 0
        mi = np.sum(pxy[nzs] * np.log2(pxy[nzs] / (px_py[nzs] + 1e-10)))
        return float(mi)
    
    def _entropy(self, image):
        """Calculate image entropy."""
        gray = cv2.cvtColor(image, cv2.COLOR_RGB2GRAY) if len(image.shape) == 3 else image
        hist = cv2.calcHist([gray], [0], None, [256], [0, 256])
        hist = hist / (hist.sum() + 1e-10)
        entropy = -np.sum(hist * np.log2(hist + 1e-10))
        return float(entropy)
    
    def _edge_preservation(self):
        """Calculate edge preservation index Q^(AB/F)."""
        def sobel_strength(img):
            gray = cv2.cvtColor(img, cv2.COLOR_RGB2GRAY) if len(img.shape) == 3 else img
            gx = cv2.Sobel(gray, cv2.CV_64F, 1, 0, ksize=3)
            gy = cv2.Sobel(gray, cv2.CV_64F, 0, 1, ksize=3)
            return np.sqrt(gx**2 + gy**2)
        
        s_rgb = sobel_strength(self.rgb)
        s_ir = sobel_strength(self.ir)
        s_fused = sobel_strength(self.fused)
        
        w_rgb = s_rgb / (s_rgb + s_ir + 1e-6)
        w_ir = s_ir / (s_rgb + s_ir + 1e-6)
        
        C = 1e-4
        q_rgb = (2 * s_rgb * s_fused + C) / (s_rgb**2 + s_fused**2 + C)
        q_ir = (2 * s_ir * s_fused + C) / (s_ir**2 + s_fused**2 + C)
        
        qabf = np.mean(q_rgb * w_rgb + q_ir * w_ir)
        return float(qabf)
    
    def _edge_intensity(self, image):
        """Calculate average edge intensity."""
        gray = cv2.cvtColor(image, cv2.COLOR_RGB2GRAY) if len(image.shape) == 3 else image
        gx = cv2.Sobel(gray, cv2.CV_64F, 1, 0, ksize=3)
        gy = cv2.Sobel(gray, cv2.CV_64F, 0, 1, ksize=3)
        edge_int = np.mean(np.sqrt(gx**2 + gy**2))
        return float(edge_int)
    
    def _spatial_frequency(self, image):
        """Calculate spatial frequency."""
        gray = cv2.cvtColor(image, cv2.COLOR_RGB2GRAY) if len(image.shape) == 3 else image
        rf = np.sqrt(np.mean((gray[:, 1:] - gray[:, :-1])**2))
        cf = np.sqrt(np.mean((gray[1:, :] - gray[:-1, :])**2))
        sf = np.sqrt(rf**2 + cf**2)
        return float(sf)
    
    def _average_gradient(self, image):
        """Calculate average gradient."""
        gray = cv2.cvtColor(image, cv2.COLOR_RGB2GRAY) if len(image.shape) == 3 else image
        dx = gray[:, 1:] - gray[:, :-1]
        dy = gray[1:, :] - gray[:-1, :]
        ag = np.mean(np.sqrt((dx[:-1, :]**2 + dy[:, :-1]**2) / 2))
        return float(ag)
    
    def _fusion_factor(self):
        """Calculate fusion factor (balance measure)."""
        mi_rgb = self.results.get('MI_RGB', 0)
        mi_ir = self.results.get('MI_IR', 0)
        ff = abs(mi_rgb - mi_ir) / (mi_rgb + mi_ir + 1e-6)
        return float(ff)
    
    def _overall_score(self):
        """Calculate weighted overall quality score."""
        ssim_score = self.results.get('SSIM', 0)
        mi_score = min(self.results.get('MI_Total', 0) / 5.0, 1.0)
        edge_score = self.results.get('Edge_Preservation_QAB', 0)
        sf_fused = self.results.get('Spatial_Freq_Fused', 0)
        sf_max = max(self.results.get('Spatial_Freq_RGB', 0), 
                    self.results.get('Spatial_Freq_IR', 0))
        sf_score = min(sf_fused / (sf_max + 1e-6), 1.0)
        ff_score = 1.0 - self.results.get('Fusion_Factor', 0)
        
        overall = (0.3 * ssim_score + 0.25 * mi_score + 0.25 * edge_score + 
                  0.1 * sf_score + 0.1 * ff_score)
        return float(overall)
    
    def get_grade(self):
        """Get quality grade based on overall score."""
        score = self.results.get('Overall_Score', 0)
        if score >= 0.85:
            return 'A+', 'Excellent'
        elif score >= 0.75:
            return 'A', 'Very Good'
        elif score >= 0.65:
            return 'B', 'Good'
        elif score >= 0.55:
            return 'C', 'Acceptable'
        else:
            return 'F', 'Poor'
    
    def print_report(self):
        """Print formatted evaluation report."""
        grade, quality = self.get_grade()
        
        print("\n" + "="*70)
        print("FUSION QUALITY EVALUATION REPORT")
        print("="*70)
        
        print("\n1. STRUCTURAL QUALITY")
        print("-" * 70)
        ssim_val = self.results['SSIM']
        ssim_status = "✓ Excellent" if ssim_val > 0.9 else "✓ Good" if ssim_val > 0.7 else "✗ Poor"
        print(f"   SSIM:                {ssim_val:.4f}    {ssim_status}")
        print(f"   PSNR (vs RGB):       {self.results['PSNR_RGB']:.2f} dB")
        print(f"   PSNR (vs IR):        {self.results['PSNR_IR']:.2f} dB")
        
        print("\n2. INFORMATION CONTENT")
        print("-" * 70)
        mi_total = self.results['MI_Total']
        mi_status = "✓ Good" if mi_total > 2.0 else "⚠ Moderate" if mi_total > 1.0 else "✗ Poor"
        print(f"   Mutual Info (RGB):   {self.results['MI_RGB']:.4f}")
        print(f"   Mutual Info (IR):    {self.results['MI_IR']:.4f}")
        print(f"   MI Total:            {mi_total:.4f}    {mi_status}")
        print(f"   Entropy (Fused):     {self.results['Entropy_Fused']:.4f}")
        print(f"   Entropy (RGB):       {self.results['Entropy_RGB']:.4f}")
        print(f"   Entropy (IR):        {self.results['Entropy_IR']:.4f}")
        
        print("\n3. EDGE PRESERVATION")
        print("-" * 70)
        qab = self.results['Edge_Preservation_QAB']
        qab_status = "✓ Excellent" if qab > 0.8 else "✓ Good" if qab > 0.6 else "✗ Poor"
        print(f"   Q^(AB/F):            {qab:.4f}    {qab_status}")
        print(f"   Edge Int. (Fused):   {self.results['Edge_Intensity_Fused']:.2f}")
        print(f"   Edge Int. (RGB):     {self.results['Edge_Intensity_RGB']:.2f}")
        print(f"   Edge Int. (IR):      {self.results['Edge_Intensity_IR']:.2f}")
        
        print("\n4. VISUAL QUALITY")
        print("-" * 70)
        sf_fused = self.results['Spatial_Freq_Fused']
        sf_max = max(self.results['Spatial_Freq_RGB'], self.results['Spatial_Freq_IR'])
        sf_status = "✓ Improved" if sf_fused >= sf_max else "✗ Degraded"
        print(f"   Spatial Freq (Fused): {sf_fused:.4f}    {sf_status}")
        print(f"   Spatial Freq (RGB):   {self.results['Spatial_Freq_RGB']:.4f}")
        print(f"   Spatial Freq (IR):    {self.results['Spatial_Freq_IR']:.4f}")
        print(f"   Std Dev (Fused):      {self.results['Std_Dev_Fused']:.2f}")
        print(f"   Avg Gradient (Fused): {self.results['Avg_Gradient_Fused']:.4f}")
        
        print("\n5. FUSION SPECIFIC")
        print("-" * 70)
        ff = self.results['Fusion_Factor']
        ff_status = "✓ Balanced" if ff < 0.3 else "⚠ Moderate" if ff < 0.5 else "✗ Unbalanced"
        print(f"   Fusion Factor:       {ff:.4f}    {ff_status}")
        print(f"                        (0 = balanced, 1 = unbalanced)")
        
        print("\n6. OVERALL ASSESSMENT")
        print("=" * 70)
        overall = self.results['Overall_Score']
        print(f"   Overall Score:       {overall:.4f}")
        print(f"   Quality Grade:       {grade} ({quality})")
        print("=" * 70)
        
        print("\nGrading Scale:")
        print("   A+ (≥0.85): Excellent  |  A (≥0.75): Very Good  |  B (≥0.65): Good")
        print("   C (≥0.55): Acceptable  |  F (<0.55): Poor")
        print()
    
    def generate_comparison_figure(self, output_path, title="Fusion Comparison"):
        """Generate side-by-side comparison figure for research paper."""
        fig = plt.figure(figsize=(15, 5))
        gs = GridSpec(1, 3, figure=fig)
        
        # RGB Image
        ax1 = fig.add_subplot(gs[0, 0])
        ax1.imshow(self.rgb)
        ax1.set_title('RGB Image', fontsize=12, fontweight='bold')
        ax1.axis('off')
        
        # IR Image
        ax2 = fig.add_subplot(gs[0, 1])
        ax2.imshow(self.ir, cmap='gray')
        ax2.set_title('IR Image', fontsize=12, fontweight='bold')
        ax2.axis('off')
        
        # Fused Image
        ax3 = fig.add_subplot(gs[0, 2])
        ax3.imshow(self.fused)
        ax3.set_title(f'Fused Image (Score: {self.results["Overall_Score"]:.3f})', 
                     fontsize=12, fontweight='bold')
        ax3.axis('off')
        
        plt.suptitle(title, fontsize=14, fontweight='bold', y=0.98)
        plt.tight_layout()
        plt.savefig(output_path, dpi=300, bbox_inches='tight')
        plt.close()
        print(f"  ✓ Comparison figure saved: {output_path}")
    
    def generate_metrics_chart(self, output_path):
        """Generate bar chart of key metrics for research paper."""
        fig, axes = plt.subplots(2, 2, figsize=(12, 10))
        
        # 1. Structural Quality
        ax = axes[0, 0]
        metrics = ['SSIM', 'PSNR\n(RGB)', 'PSNR\n(IR)']
        values = [self.results['SSIM'], 
                 self.results['PSNR_RGB']/100,  # Normalize
                 self.results['PSNR_IR']/100]
        colors = ['#2ecc71', '#3498db', '#e74c3c']
        bars = ax.bar(metrics, values, color=colors, alpha=0.7, edgecolor='black')
        ax.set_ylabel('Score (normalized)', fontsize=10)
        ax.set_title('Structural Quality Metrics', fontsize=11, fontweight='bold')
        ax.set_ylim([0, 1.0])
        ax.grid(axis='y', alpha=0.3)
        for bar, val in zip(bars, values):
            height = bar.get_height()
            ax.text(bar.get_x() + bar.get_width()/2., height,
                   f'{val:.3f}', ha='center', va='bottom', fontsize=9)
        
        # 2. Information Theory
        ax = axes[0, 1]
        metrics = ['MI\n(RGB)', 'MI\n(IR)', 'Entropy\n(Fused)']
        values = [self.results['MI_RGB'], 
                 self.results['MI_IR'],
                 self.results['Entropy_Fused']/8]  # Normalize entropy
        colors = ['#9b59b6', '#f39c12', '#1abc9c']
        bars = ax.bar(metrics, values, color=colors, alpha=0.7, edgecolor='black')
        ax.set_ylabel('Score', fontsize=10)
        ax.set_title('Information Theory Metrics', fontsize=11, fontweight='bold')
        ax.grid(axis='y', alpha=0.3)
        for bar, val in zip(bars, [self.results['MI_RGB'], self.results['MI_IR'], 
                                     self.results['Entropy_Fused']]):
            height = bar.get_height()
            ax.text(bar.get_x() + bar.get_width()/2., height,
                   f'{val:.2f}', ha='center', va='bottom', fontsize=9)
        
        # 3. Edge Preservation
        ax = axes[1, 0]
        metrics = ['Q^AB/F', 'Edge Int.\n(Fused)', 'Spatial\nFreq']
        values = [self.results['Edge_Preservation_QAB'],
                 self.results['Edge_Intensity_Fused']/100,  # Normalize
                 self.results['Spatial_Freq_Fused']/100]
        colors = ['#e67e22', '#16a085', '#8e44ad']
        bars = ax.bar(metrics, values, color=colors, alpha=0.7, edgecolor='black')
        ax.set_ylabel('Score (normalized)', fontsize=10)
        ax.set_title('Edge & Spatial Quality', fontsize=11, fontweight='bold')
        ax.grid(axis='y', alpha=0.3)
        for bar, val in zip(bars, [self.results['Edge_Preservation_QAB'],
                                     self.results['Edge_Intensity_Fused'],
                                     self.results['Spatial_Freq_Fused']]):
            height = bar.get_height()
            ax.text(bar.get_x() + bar.get_width()/2., height,
                   f'{val:.2f}', ha='center', va='bottom', fontsize=9)
        
        # 4. Overall Assessment
        ax = axes[1, 1]
        grade, quality = self.get_grade()
        metrics = ['Overall\nScore', 'Fusion\nBalance']
        values = [self.results['Overall_Score'], 
                 1.0 - self.results['Fusion_Factor']]  # Invert for better visualization
        colors = ['#27ae60', '#c0392b']
        bars = ax.bar(metrics, values, color=colors, alpha=0.7, edgecolor='black')
        ax.set_ylabel('Score', fontsize=10)
        ax.set_title(f'Overall Assessment: Grade {grade}', fontsize=11, fontweight='bold')
        ax.set_ylim([0, 1.0])
        ax.grid(axis='y', alpha=0.3)
        for bar, val in zip(bars, values):
            height = bar.get_height()
            ax.text(bar.get_x() + bar.get_width()/2., height,
                   f'{val:.3f}', ha='center', va='bottom', fontsize=9)
        
        plt.tight_layout()
        plt.savefig(output_path, dpi=300, bbox_inches='tight')
        plt.close()
        print(f"  ✓ Metrics chart saved: {output_path}")
    
    def generate_latex_table(self, output_path):
        """Generate LaTeX-formatted table for research paper."""
        latex = """\\begin{table}[h]
\\centering
\\caption{Quantitative Evaluation of RGB-IR Fusion Quality}
\\label{tab:fusion_metrics}
\\begin{tabular}{|l|c|c|}
\\hline
\\textbf{Metric Category} & \\textbf{Metric} & \\textbf{Value} \\\\
\\hline
\\hline
"""
        # Structural Quality
        latex += f"""\\multirow{{3}}{{*}}{{Structural Quality}} & SSIM & {self.results['SSIM']:.4f} \\\\
                                         & PSNR (RGB) & {self.results['PSNR_RGB']:.2f} dB \\\\
                                         & PSNR (IR) & {self.results['PSNR_IR']:.2f} dB \\\\
\\hline
"""
        
        # Information Theory
        latex += f"""\\multirow{{4}}{{*}}{{Information Theory}} & MI (RGB) & {self.results['MI_RGB']:.4f} \\\\
                                         & MI (IR) & {self.results['MI_IR']:.4f} \\\\
                                         & MI Total & {self.results['MI_Total']:.4f} \\\\
                                         & Entropy (Fused) & {self.results['Entropy_Fused']:.4f} \\\\
\\hline
"""
        
        # Edge Quality
        latex += f"""\\multirow{{3}}{{*}}{{Edge Quality}} & $Q^{{AB/F}}$ & {self.results['Edge_Preservation_QAB']:.4f} \\\\
                                         & Edge Intensity & {self.results['Edge_Intensity_Fused']:.2f} \\\\
                                         & Spatial Frequency & {self.results['Spatial_Freq_Fused']:.4f} \\\\
\\hline
"""
        
        # Visual Quality
        latex += f"""\\multirow{{2}}{{*}}{{Visual Quality}} & Standard Deviation & {self.results['Std_Dev_Fused']:.2f} \\\\
                                         & Average Gradient & {self.results['Avg_Gradient_Fused']:.4f} \\\\
\\hline
"""
        
        # Overall
        grade, quality = self.get_grade()
        latex += f"""\\multirow{{2}}{{*}}{{Overall}} & Fusion Factor & {self.results['Fusion_Factor']:.4f} \\\\
                                         & Overall Score & {self.results['Overall_Score']:.4f} ({grade}) \\\\
\\hline
\\end{{tabular}}
\\end{{table}}
"""
        
        with open(output_path, 'w') as f:
            f.write(latex)
        print(f"  ✓ LaTeX table saved: {output_path}")
    
    def generate_csv_table(self, output_path):
        """Generate CSV table for research paper."""
        data = {
            'Metric Category': [],
            'Metric': [],
            'Value': []
        }
        
        # Structural Quality
        data['Metric Category'].extend(['Structural Quality'] * 3)
        data['Metric'].extend(['SSIM', 'PSNR (RGB)', 'PSNR (IR)'])
        data['Value'].extend([f"{self.results['SSIM']:.4f}", 
                             f"{self.results['PSNR_RGB']:.2f} dB",
                             f"{self.results['PSNR_IR']:.2f} dB"])
        
        # Information Theory
        data['Metric Category'].extend(['Information Theory'] * 4)
        data['Metric'].extend(['MI (RGB)', 'MI (IR)', 'MI Total', 'Entropy (Fused)'])
        data['Value'].extend([f"{self.results['MI_RGB']:.4f}",
                             f"{self.results['MI_IR']:.4f}",
                             f"{self.results['MI_Total']:.4f}",
                             f"{self.results['Entropy_Fused']:.4f}"])
        
        # Edge Quality
        data['Metric Category'].extend(['Edge Quality'] * 3)
        data['Metric'].extend(['Q^AB/F', 'Edge Intensity', 'Spatial Frequency'])
        data['Value'].extend([f"{self.results['Edge_Preservation_QAB']:.4f}",
                             f"{self.results['Edge_Intensity_Fused']:.2f}",
                             f"{self.results['Spatial_Freq_Fused']:.4f}"])
        
        # Visual Quality
        data['Metric Category'].extend(['Visual Quality'] * 2)
        data['Metric'].extend(['Standard Deviation', 'Average Gradient'])
        data['Value'].extend([f"{self.results['Std_Dev_Fused']:.2f}",
                             f"{self.results['Avg_Gradient_Fused']:.4f}"])
        
        # Overall
        grade, quality = self.get_grade()
        data['Metric Category'].extend(['Overall'] * 2)
        data['Metric'].extend(['Fusion Factor', 'Overall Score'])
        data['Value'].extend([f"{self.results['Fusion_Factor']:.4f}",
                             f"{self.results['Overall_Score']:.4f} ({grade})"])
        
        df = pd.DataFrame(data)
        df.to_csv(output_path, index=False)
        print(f"  ✓ CSV table saved: {output_path}")


def process_single(rgb_path, ir_path, fused_path, output_json=None, generate_visuals=True):
    """Evaluate single image triplet."""
    print(f"\nLoading images...")
    print(f"  RGB:   {rgb_path}")
    print(f"  IR:    {ir_path}")
    print(f"  Fused: {fused_path}")
    
    # Load images
    rgb = cv2.imread(str(rgb_path))
    rgb = cv2.cvtColor(rgb, cv2.COLOR_BGR2RGB)
    
    ir = cv2.imread(str(ir_path), cv2.IMREAD_GRAYSCALE)
    
    fused = cv2.imread(str(fused_path))
    fused = cv2.cvtColor(fused, cv2.COLOR_BGR2RGB)
    
    # Evaluate
    evaluator = FusionEvaluator(rgb, ir, fused)
    results = evaluator.evaluate_all()
    evaluator.print_report()
    
    # Generate visualizations for research paper
    if generate_visuals:
        output_base = Path(rgb_path).stem
        output_dir = Path(rgb_path).parent / 'evaluation_outputs'
        output_dir.mkdir(parents=True, exist_ok=True)
        
        print("\n📊 Generating research paper outputs...")
        
        # Comparison figure
        evaluator.generate_comparison_figure(
            output_dir / f'{output_base}_comparison.png',
            title=f'RGB-IR Fusion Comparison: {output_base}'
        )
        
        # Metrics chart
        evaluator.generate_metrics_chart(
            output_dir / f'{output_base}_metrics.png'
        )
        
        # Tables
        evaluator.generate_latex_table(
            output_dir / f'{output_base}_table.tex'
        )
        evaluator.generate_csv_table(
            output_dir / f'{output_base}_table.csv'
        )
    
    # Save JSON
    if output_json:
        results['metadata'] = {
            'rgb_path': str(rgb_path),
            'ir_path': str(ir_path),
            'fused_path': str(fused_path),
            'timestamp': datetime.now().isoformat(),
            'image_size': f"{rgb.shape[1]}x{rgb.shape[0]}"
        }
        
        with open(output_json, 'w') as f:
            json.dump(results, f, indent=2)
        print(f"\n✓ Results saved to {output_json}")
    
    return results


def process_batch(rgb_dir, ir_dir, fused_dir, output_dir):
    """Evaluate batch of image triplets."""
    rgb_dir = Path(rgb_dir)
    ir_dir = Path(ir_dir)
    fused_dir = Path(fused_dir)
    output_dir = Path(output_dir)
    output_dir.mkdir(parents=True, exist_ok=True)
    
    # Find matching files
    rgb_files = sorted(list(rgb_dir.glob('*.jpg')) + list(rgb_dir.glob('*.png')))
    
    all_results = []
    
    for rgb_path in rgb_files:
        name = rgb_path.stem
        ir_path = ir_dir / rgb_path.name
        
        # Find fused image (might have different naming)
        fused_candidates = list(fused_dir.glob(f"*{name}*.jpg")) + list(fused_dir.glob(f"*{name}*.png"))
        
        if not ir_path.exists():
            print(f"⚠ Skipping {name}: IR image not found")
            continue
        
        if not fused_candidates:
            print(f"⚠ Skipping {name}: Fused image not found")
            continue
        
        fused_path = fused_candidates[0]
        
        print(f"\n{'='*70}")
        print(f"Processing: {name}")
        print(f"{'='*70}")
        
        try:
            output_json = output_dir / f"{name}_evaluation.json"
            results = process_single(rgb_path, ir_path, fused_path, output_json, generate_visuals=True)
            results['filename'] = name
            all_results.append(results)
        except Exception as e:
            print(f"✗ Error processing {name}: {e}")
            import traceback
            traceback.print_exc()
    
    # Generate batch comparison visualizations
    if all_results:
        print(f"\n{'='*70}")
        print("📊 GENERATING BATCH COMPARISON CHARTS")
        print(f"{'='*70}")
        
        generate_batch_comparison(all_results, output_dir)
        
        # Save summary
        summary_path = output_dir / "evaluation_summary.json"
        with open(summary_path, 'w') as f:
            json.dump(all_results, f, indent=2)
        
        # Print summary statistics
        print(f"\n{'='*70}")
        print("BATCH EVALUATION SUMMARY")
        print(f"{'='*70}")
        print(f"Total images evaluated: {len(all_results)}")
        
        avg_ssim = np.mean([r['SSIM'] for r in all_results])
        avg_mi = np.mean([r['MI_Total'] for r in all_results])
        avg_qab = np.mean([r['Edge_Preservation_QAB'] for r in all_results])
        avg_overall = np.mean([r['Overall_Score'] for r in all_results])
        
        print(f"\nAverage Metrics:")
        print(f"  SSIM:           {avg_ssim:.4f}")
        print(f"  MI Total:       {avg_mi:.4f}")
        print(f"  Edge Pres:      {avg_qab:.4f}")
        print(f"  Overall Score:  {avg_overall:.4f}")
        
        print(f"\n✓ Summary saved to {summary_path}")
        print(f"{'='*70}\n")


def generate_batch_comparison(all_results, output_dir):
    """Generate comprehensive comparison charts for batch evaluation."""
    
    # 1. Bar chart comparing all images
    fig, axes = plt.subplots(2, 2, figsize=(16, 12))
    
    filenames = [r['filename'] for r in all_results]
    
    # SSIM Comparison
    ax = axes[0, 0]
    ssim_vals = [r['SSIM'] for r in all_results]
    colors = ['#2ecc71' if v > 0.7 else '#e74c3c' for v in ssim_vals]
    bars = ax.bar(range(len(filenames)), ssim_vals, color=colors, alpha=0.7, edgecolor='black')
    ax.set_xlabel('Image', fontsize=11)
    ax.set_ylabel('SSIM Score', fontsize=11)
    ax.set_title('Structural Similarity (SSIM) Comparison', fontsize=12, fontweight='bold')
    ax.set_xticks(range(len(filenames)))
    ax.set_xticklabels(filenames, rotation=45, ha='right')
    ax.axhline(y=0.7, color='r', linestyle='--', alpha=0.5, label='Good Threshold')
    ax.legend()
    ax.grid(axis='y', alpha=0.3)
    
    # MI Total Comparison
    ax = axes[0, 1]
    mi_vals = [r['MI_Total'] for r in all_results]
    colors = ['#3498db' if v > 2.0 else '#f39c12' for v in mi_vals]
    bars = ax.bar(range(len(filenames)), mi_vals, color=colors, alpha=0.7, edgecolor='black')
    ax.set_xlabel('Image', fontsize=11)
    ax.set_ylabel('MI Total', fontsize=11)
    ax.set_title('Mutual Information Comparison', fontsize=12, fontweight='bold')
    ax.set_xticks(range(len(filenames)))
    ax.set_xticklabels(filenames, rotation=45, ha='right')
    ax.axhline(y=2.0, color='r', linestyle='--', alpha=0.5, label='Good Threshold')
    ax.legend()
    ax.grid(axis='y', alpha=0.3)
    
    # Edge Preservation Comparison
    ax = axes[1, 0]
    qab_vals = [r['Edge_Preservation_QAB'] for r in all_results]
    colors = ['#9b59b6' if v > 0.6 else '#e67e22' for v in qab_vals]
    bars = ax.bar(range(len(filenames)), qab_vals, color=colors, alpha=0.7, edgecolor='black')
    ax.set_xlabel('Image', fontsize=11)
    ax.set_ylabel('Q^AB/F Score', fontsize=11)
    ax.set_title('Edge Preservation Comparison', fontsize=12, fontweight='bold')
    ax.set_xticks(range(len(filenames)))
    ax.set_xticklabels(filenames, rotation=45, ha='right')
    ax.axhline(y=0.6, color='r', linestyle='--', alpha=0.5, label='Good Threshold')
    ax.legend()
    ax.grid(axis='y', alpha=0.3)
    
    # Overall Score Comparison
    ax = axes[1, 1]
    overall_vals = [r['Overall_Score'] for r in all_results]
    colors = ['#27ae60' if v > 0.75 else '#f1c40f' if v > 0.55 else '#e74c3c' for v in overall_vals]
    bars = ax.bar(range(len(filenames)), overall_vals, color=colors, alpha=0.7, edgecolor='black')
    ax.set_xlabel('Image', fontsize=11)
    ax.set_ylabel('Overall Score', fontsize=11)
    ax.set_title('Overall Quality Score Comparison', fontsize=12, fontweight='bold')
    ax.set_xticks(range(len(filenames)))
    ax.set_xticklabels(filenames, rotation=45, ha='right')
    ax.axhline(y=0.75, color='g', linestyle='--', alpha=0.5, label='A Grade')
    ax.axhline(y=0.55, color='orange', linestyle='--', alpha=0.5, label='C Grade')
    ax.legend()
    ax.grid(axis='y', alpha=0.3)
    
    plt.tight_layout()
    output_path = output_dir / 'batch_comparison_charts.png'
    plt.savefig(output_path, dpi=300, bbox_inches='tight')
    plt.close()
    print(f"  ✓ Batch comparison charts saved: {output_path}")
    
    # 2. Heatmap of all metrics
    fig, ax = plt.subplots(figsize=(14, 8))
    
    metrics_data = []
    metric_names = ['SSIM', 'MI Total', 'Q^AB/F', 'Entropy', 'Spatial Freq', 'Overall Score']
    
    for result in all_results:
        metrics_data.append([
            result['SSIM'],
            result['MI_Total'] / 5.0,  # Normalize
            result['Edge_Preservation_QAB'],
            result['Entropy_Fused'] / 8.0,  # Normalize
            result['Spatial_Freq_Fused'] / 100.0,  # Normalize
            result['Overall_Score']
        ])
    
    metrics_df = pd.DataFrame(metrics_data, columns=metric_names, index=filenames)
    
    sns.heatmap(metrics_df.T, annot=True, fmt='.3f', cmap='RdYlGn', 
                cbar_kws={'label': 'Normalized Score'},
                linewidths=0.5, ax=ax)
    ax.set_title('Comprehensive Metrics Heatmap (All Images)', fontsize=14, fontweight='bold', pad=20)
    ax.set_xlabel('Image', fontsize=12)
    ax.set_ylabel('Metric', fontsize=12)
    
    plt.tight_layout()
    output_path = output_dir / 'metrics_heatmap.png'
    plt.savefig(output_path, dpi=300, bbox_inches='tight')
    plt.close()
    print(f"  ✓ Metrics heatmap saved: {output_path}")
    
    # 3. Summary CSV table
    summary_data = {
        'Image': filenames,
        'SSIM': [r['SSIM'] for r in all_results],
        'MI_Total': [r['MI_Total'] for r in all_results],
        'Q^AB/F': [r['Edge_Preservation_QAB'] for r in all_results],
        'Entropy': [r['Entropy_Fused'] for r in all_results],
        'Spatial_Freq': [r['Spatial_Freq_Fused'] for r in all_results],
        'Overall_Score': [r['Overall_Score'] for r in all_results]
    }
    
    df = pd.DataFrame(summary_data)
    df.to_csv(output_dir / 'batch_summary_table.csv', index=False, float_format='%.4f')
    print(f"  ✓ Batch summary CSV saved: {output_dir / 'batch_summary_table.csv'}")
    
    # 4. LaTeX table for batch results
    latex = """\\begin{table}[h]
\\centering
\\caption{Batch Evaluation Results: RGB-IR Fusion Quality Metrics}
\\label{tab:batch_fusion_results}
\\resizebox{\\textwidth}{!}{%
\\begin{tabular}{|l|c|c|c|c|c|c|}
\\hline
\\textbf{Image} & \\textbf{SSIM} & \\textbf{MI Total} & \\textbf{$Q^{AB/F}$} & \\textbf{Entropy} & \\textbf{SF} & \\textbf{Overall} \\\\
\\hline
\\hline
"""
    
    for result in all_results:
        name = result['filename']
        latex += f"""{name} & {result['SSIM']:.4f} & {result['MI_Total']:.4f} & {result['Edge_Preservation_QAB']:.4f} & {result['Entropy_Fused']:.4f} & {result['Spatial_Freq_Fused']:.4f} & {result['Overall_Score']:.4f} \\\\
"""
    
    # Add averages
    avg_ssim = np.mean([r['SSIM'] for r in all_results])
    avg_mi = np.mean([r['MI_Total'] for r in all_results])
    avg_qab = np.mean([r['Edge_Preservation_QAB'] for r in all_results])
    avg_ent = np.mean([r['Entropy_Fused'] for r in all_results])
    avg_sf = np.mean([r['Spatial_Freq_Fused'] for r in all_results])
    avg_overall = np.mean([r['Overall_Score'] for r in all_results])
    
    latex += f"""\\hline
\\textbf{{Average}} & \\textbf{{{avg_ssim:.4f}}} & \\textbf{{{avg_mi:.4f}}} & \\textbf{{{avg_qab:.4f}}} & \\textbf{{{avg_ent:.4f}}} & \\textbf{{{avg_sf:.4f}}} & \\textbf{{{avg_overall:.4f}}} \\\\
\\hline
\\end{{tabular}}%
}}
\\end{{table}}
"""
    
    with open(output_dir / 'batch_results_table.tex', 'w') as f:
        f.write(latex)
    print(f"  ✓ Batch LaTeX table saved: {output_dir / 'batch_results_table.tex'}")


def main():
    parser = argparse.ArgumentParser(
        description='Evaluate RGB-IR Fusion Quality',
        formatter_class=argparse.RawDescriptionHelpFormatter,
        epilog="""
Examples:
  # Single image evaluation
  python evaluate_fusion.py --rgb rgb1.jpg --ir ir1.jpg --fused fused.jpg
  
  # Batch evaluation
  python evaluate_fusion.py --rgb_dir rgb_folder --ir_dir ir_folder --fused_dir fused_folder
  
  # Save results to JSON
  python evaluate_fusion.py --rgb rgb1.jpg --ir ir1.jpg --fused fused.jpg --output results.json
        """
    )
    
    parser.add_argument('--rgb', type=str, help='Path to RGB image')
    parser.add_argument('--ir', type=str, help='Path to IR image')
    parser.add_argument('--fused', type=str, help='Path to fused image')
    parser.add_argument('--rgb_dir', type=str, help='Directory with RGB images')
    parser.add_argument('--ir_dir', type=str, help='Directory with IR images')
    parser.add_argument('--fused_dir', type=str, help='Directory with fused images')
    parser.add_argument('--output', type=str, help='Output JSON file for single image')
    parser.add_argument('--output_dir', type=str, default='evaluation_results',
                       help='Output directory for batch results')
    parser.add_argument('--no-visuals', action='store_true',
                       help='Skip generating visualization outputs (tables, charts, figures)')
    
    args = parser.parse_args()
    
    if args.rgb and args.ir and args.fused:
        # Single image mode
        process_single(Path(args.rgb), Path(args.ir), Path(args.fused), 
                      args.output, generate_visuals=not args.no_visuals)
    elif args.rgb_dir and args.ir_dir and args.fused_dir:
        # Batch mode
        process_batch(args.rgb_dir, args.ir_dir, args.fused_dir, args.output_dir)
    else:
        parser.print_help()
        print("\nError: Provide either (--rgb, --ir, --fused) or (--rgb_dir, --ir_dir, --fused_dir)")


if __name__ == '__main__':
    main()
