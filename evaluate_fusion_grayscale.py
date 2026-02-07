"""
RGB-IR Grayscale Fusion Evaluation Script

Specialized for evaluating monochromatic (grayscale) fusion outputs.
Adjusts metrics to be fair when fused image is grayscale.

Usage:
    python evaluate_fusion_grayscale.py --rgb rgb1.jpg --ir ir1.jpg --fused fused_gray.png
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
matplotlib.use('Agg')
from matplotlib.patches import Circle
import pandas as pd


class GrayscaleFusionEvaluator:
    """Evaluation suite for grayscale fusion outputs."""
    
    def __init__(self, rgb, ir, fused_gray):
        """
        Initialize evaluator.
        
        Args:
            rgb: RGB source image (will be converted to grayscale for comparison)
            ir: IR source image (grayscale)
            fused_gray: Fused output image (grayscale)
        """
        self.rgb = rgb
        self.ir = ir
        self.fused_gray = fused_gray if len(fused_gray.shape) == 2 else cv2.cvtColor(fused_gray, cv2.COLOR_RGB2GRAY)
        
        # Convert RGB to grayscale for fair comparison
        self.rgb_gray = cv2.cvtColor(rgb, cv2.COLOR_RGB2GRAY) if len(rgb.shape) == 3 else rgb
        
        self.results = {}
    
    def evaluate_all(self):
        """Run all evaluation metrics."""
        print("\nRunning grayscale fusion evaluation...")
        
        # 1. Structural Quality (adjusted for grayscale)
        print("  Computing structural quality metrics...")
        self.results['SSIM_vs_RGB_Gray'] = self._calculate_ssim(self.rgb_gray)
        self.results['SSIM_vs_IR'] = self._calculate_ssim(self.ir)
        self.results['PSNR_vs_RGB_Gray'] = self._calculate_psnr(self.rgb_gray)
        self.results['PSNR_vs_IR'] = self._calculate_psnr(self.ir)
        
        # 2. Information Theory (still valid)
        print("  Computing information theory metrics...")
        self.results['MI_RGB'] = self._mutual_information(self.rgb_gray)
        self.results['MI_IR'] = self._mutual_information(self.ir)
        self.results['MI_Total'] = self.results['MI_RGB'] + self.results['MI_IR']
        self.results['Entropy_Fused'] = self._entropy(self.fused_gray)
        self.results['Entropy_RGB'] = self._entropy(self.rgb_gray)
        self.results['Entropy_IR'] = self._entropy(self.ir)
        
        # 3. Edge Preservation (still valid)
        print("  Computing edge preservation...")
        self.results['Edge_Preservation_QAB'] = self._edge_preservation()
        self.results['Edge_Intensity_Fused'] = self._edge_intensity(self.fused_gray)
        self.results['Edge_Intensity_RGB'] = self._edge_intensity(self.rgb_gray)
        self.results['Edge_Intensity_IR'] = self._edge_intensity(self.ir)
        
        # 4. Visual Quality (still valid)
        print("  Computing visual quality metrics...")
        self.results['Spatial_Freq_Fused'] = self._spatial_frequency(self.fused_gray)
        self.results['Spatial_Freq_RGB'] = self._spatial_frequency(self.rgb_gray)
        self.results['Spatial_Freq_IR'] = self._spatial_frequency(self.ir)
        self.results['Std_Dev_Fused'] = float(np.std(self.fused_gray))
        self.results['Std_Dev_RGB'] = float(np.std(self.rgb_gray))
        self.results['Std_Dev_IR'] = float(np.std(self.ir))
        self.results['Avg_Gradient_Fused'] = self._average_gradient(self.fused_gray)
        self.results['Avg_Gradient_RGB'] = self._average_gradient(self.rgb_gray)
        self.results['Avg_Gradient_IR'] = self._average_gradient(self.ir)
        
        # 5. Fusion Specific
        print("  Computing fusion-specific metrics...")
        self.results['Fusion_Factor'] = self._fusion_factor()
        self.results['Overall_Score'] = self._overall_score()
        
        print("  ✓ Evaluation complete!")
        return self.results
    
    def _calculate_ssim(self, reference):
        """Calculate Structural Similarity Index."""
        return float(ssim(reference, self.fused_gray, data_range=255))
    
    def _calculate_psnr(self, reference):
        """Calculate Peak Signal-to-Noise Ratio."""
        return float(psnr(reference, self.fused_gray, data_range=255))
    
    def _mutual_information(self, source):
        """Calculate Mutual Information between source and fused."""
        hist_2d, _, _ = np.histogram2d(source.ravel(), self.fused_gray.ravel(), bins=256)
        pxy = hist_2d / float(np.sum(hist_2d))
        px = np.sum(pxy, axis=1)
        py = np.sum(pxy, axis=0)
        px_py = px[:, None] * py[None, :]
        
        nzs = pxy > 0
        mi = np.sum(pxy[nzs] * np.log2(pxy[nzs] / (px_py[nzs] + 1e-10)))
        return float(mi)
    
    def _entropy(self, image):
        """Calculate image entropy."""
        hist = cv2.calcHist([image.astype(np.uint8)], [0], None, [256], [0, 256])
        hist = hist / (hist.sum() + 1e-10)
        entropy = -np.sum(hist * np.log2(hist + 1e-10))
        return float(entropy)
    
    def _edge_preservation(self):
        """Calculate edge preservation index Q^(AB/F)."""
        def sobel_strength(img):
            gx = cv2.Sobel(img, cv2.CV_64F, 1, 0, ksize=3)
            gy = cv2.Sobel(img, cv2.CV_64F, 0, 1, ksize=3)
            return np.sqrt(gx**2 + gy**2)
        
        s_rgb = sobel_strength(self.rgb_gray)
        s_ir = sobel_strength(self.ir)
        s_fused = sobel_strength(self.fused_gray)
        
        w_rgb = s_rgb / (s_rgb + s_ir + 1e-6)
        w_ir = s_ir / (s_rgb + s_ir + 1e-6)
        
        C = 1e-4
        q_rgb = (2 * s_rgb * s_fused + C) / (s_rgb**2 + s_fused**2 + C)
        q_ir = (2 * s_ir * s_fused + C) / (s_ir**2 + s_fused**2 + C)
        
        qabf = np.mean(q_rgb * w_rgb + q_ir * w_ir)
        return float(qabf)
    
    def _edge_intensity(self, image):
        """Calculate average edge intensity."""
        gx = cv2.Sobel(image, cv2.CV_64F, 1, 0, ksize=3)
        gy = cv2.Sobel(image, cv2.CV_64F, 0, 1, ksize=3)
        edge_int = np.mean(np.sqrt(gx**2 + gy**2))
        return float(edge_int)
    
    def _spatial_frequency(self, image):
        """Calculate spatial frequency."""
        rf = np.sqrt(np.mean((image[:, 1:] - image[:, :-1])**2))
        cf = np.sqrt(np.mean((image[1:, :] - image[:-1, :])**2))
        sf = np.sqrt(rf**2 + cf**2)
        return float(sf)
    
    def _average_gradient(self, image):
        """Calculate average gradient."""
        dx = image[:, 1:] - image[:, :-1]
        dy = image[1:, :] - image[:-1, :]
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
        # For grayscale, use average of RGB_Gray and IR SSIM
        ssim_avg = (self.results.get('SSIM_vs_RGB_Gray', 0) + 
                   self.results.get('SSIM_vs_IR', 0)) / 2.0
        
        mi_score = min(self.results.get('MI_Total', 0) / 5.0, 1.0)
        edge_score = self.results.get('Edge_Preservation_QAB', 0)
        
        sf_fused = self.results.get('Spatial_Freq_Fused', 0)
        sf_max = max(self.results.get('Spatial_Freq_RGB', 0), 
                    self.results.get('Spatial_Freq_IR', 0))
        sf_score = min(sf_fused / (sf_max + 1e-6), 1.0)
        
        ff_score = 1.0 - self.results.get('Fusion_Factor', 0)
        
        overall = (0.3 * ssim_avg + 0.25 * mi_score + 0.25 * edge_score + 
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
        print("GRAYSCALE FUSION QUALITY EVALUATION REPORT")
        print("="*70)
        print("\n⚠ NOTE: Fused image is grayscale. RGB converted to grayscale for")
        print("  fair comparison. Color-based metrics are not applicable.")
        print()
        
        print("\n1. STRUCTURAL QUALITY (Grayscale Comparison)")
        print("-" * 70)
        ssim_rgb = self.results['SSIM_vs_RGB_Gray']
        ssim_ir = self.results['SSIM_vs_IR']
        ssim_avg = (ssim_rgb + ssim_ir) / 2.0
        ssim_status = "✓ Excellent" if ssim_avg > 0.9 else "✓ Good" if ssim_avg > 0.7 else "✗ Poor"
        print(f"   SSIM (vs RGB Gray):  {ssim_rgb:.4f}")
        print(f"   SSIM (vs IR):        {ssim_ir:.4f}")
        print(f"   SSIM Average:        {ssim_avg:.4f}    {ssim_status}")
        print(f"   PSNR (vs RGB Gray):  {self.results['PSNR_vs_RGB_Gray']:.2f} dB")
        print(f"   PSNR (vs IR):        {self.results['PSNR_vs_IR']:.2f} dB")
        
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
        
        print("\n📝 Evaluation Notes:")
        print("   • RGB converted to grayscale for fair structural comparison")
        print("   • Color preservation metrics not applicable")
        print("   • Edge and information metrics fully valid")
        print()
    
    def generate_radar_chart(self, output_path, title="Grayscale Fusion Quality"):
        """Generate radar/spider chart for research paper."""
        # Normalize all metrics to 0-1 scale for radar chart
        metrics = {
            'SSIM\nAverage': (self.results['SSIM_vs_RGB_Gray'] + self.results['SSIM_vs_IR']) / 2.0,
            'MI\nTotal': min(self.results['MI_Total'] / 5.0, 1.0),
            'Edge\nPreserv.': self.results['Edge_Preservation_QAB'],
            'Entropy': self.results['Entropy_Fused'] / 8.0,
            'Spatial\nFreq.': min(self.results['Spatial_Freq_Fused'] / 100.0, 1.0),
            'Fusion\nBalance': 1.0 - self.results['Fusion_Factor']
        }
        
        categories = list(metrics.keys())
        values = list(metrics.values())
        
        # Number of variables
        N = len(categories)
        
        # Compute angle for each axis
        angles = [n / float(N) * 2 * np.pi for n in range(N)]
        values += values[:1]  # Complete the circle
        angles += angles[:1]
        
        # Initialize the plot
        fig, ax = plt.subplots(figsize=(10, 10), subplot_kw=dict(projection='polar'))
        
        # Draw one axis per variable and add labels
        ax.set_theta_offset(np.pi / 2)
        ax.set_theta_direction(-1)
        ax.set_xticks(angles[:-1])
        ax.set_xticklabels(categories, size=12, fontweight='bold')
        
        # Draw ylabels
        ax.set_ylim(0, 1)
        ax.set_yticks([0.2, 0.4, 0.6, 0.8, 1.0])
        ax.set_yticklabels(['0.2', '0.4', '0.6', '0.8', '1.0'], size=10, color='grey')
        ax.set_rlabel_position(30)
        
        # Plot data
        ax.plot(angles, values, 'o-', linewidth=3, color='#2ecc71', label='Fusion Quality', markersize=8)
        ax.fill(angles, values, alpha=0.25, color='#2ecc71')
        
        # Add grid circles for reference
        for y in [0.2, 0.4, 0.6, 0.8, 1.0]:
            ax.plot(angles, [y]*len(angles), '--', linewidth=0.5, color='gray', alpha=0.3)
        
        # Add quality regions
        excellent_circle = [0.85] * len(angles)
        good_circle = [0.65] * len(angles)
        ax.fill_between(angles, excellent_circle, [1.0]*len(angles), alpha=0.1, color='green', label='Excellent (>0.85)')
        ax.fill_between(angles, good_circle, excellent_circle, alpha=0.1, color='yellow', label='Good (0.65-0.85)')
        
        # Add title and legend
        grade, quality = self.get_grade()
        plt.title(f'{title}\nGrade: {grade} ({quality}) | Score: {self.results["Overall_Score"]:.3f}', 
                 size=14, fontweight='bold', pad=20)
        plt.legend(loc='upper right', bbox_to_anchor=(1.3, 1.1), fontsize=10)
        
        plt.tight_layout()
        plt.savefig(output_path, dpi=300, bbox_inches='tight')
        plt.close()
        print(f"  ✓ Radar chart saved: {output_path}")
    
    def generate_comparison_image(self, output_path, title="Grayscale Fusion Comparison"):
        """Generate side-by-side comparison with histograms."""
        fig = plt.figure(figsize=(16, 10))
        
        # Create grid: 2 rows, 4 columns
        # Row 1: Images (RGB_Gray, IR, Fused, Difference)
        # Row 2: Histograms for each
        
        # RGB Grayscale
        ax1 = plt.subplot(2, 4, 1)
        ax1.imshow(self.rgb_gray, cmap='gray', vmin=0, vmax=255)
        ax1.set_title('RGB (Grayscale)', fontsize=12, fontweight='bold')
        ax1.axis('off')
        
        ax5 = plt.subplot(2, 4, 5)
        ax5.hist(self.rgb_gray.ravel(), bins=256, range=(0, 256), color='blue', alpha=0.7, edgecolor='black')
        ax5.set_xlim([0, 256])
        ax5.set_title('Histogram', fontsize=10)
        ax5.set_ylabel('Frequency', fontsize=9)
        ax5.grid(alpha=0.3)
        
        # IR
        ax2 = plt.subplot(2, 4, 2)
        ax2.imshow(self.ir, cmap='hot', vmin=0, vmax=255)
        ax2.set_title('IR (Thermal)', fontsize=12, fontweight='bold')
        ax2.axis('off')
        
        ax6 = plt.subplot(2, 4, 6)
        ax6.hist(self.ir.ravel(), bins=256, range=(0, 256), color='red', alpha=0.7, edgecolor='black')
        ax6.set_xlim([0, 256])
        ax6.set_title('Histogram', fontsize=10)
        ax6.set_ylabel('Frequency', fontsize=9)
        ax6.grid(alpha=0.3)
        
        # Fused
        ax3 = plt.subplot(2, 4, 3)
        ax3.imshow(self.fused_gray, cmap='gray', vmin=0, vmax=255)
        score_text = f"Score: {self.results['Overall_Score']:.3f}"
        ax3.set_title(f'Fused Result\n{score_text}', fontsize=12, fontweight='bold', color='green')
        ax3.axis('off')
        
        ax7 = plt.subplot(2, 4, 7)
        ax7.hist(self.fused_gray.ravel(), bins=256, range=(0, 256), color='green', alpha=0.7, edgecolor='black')
        ax7.set_xlim([0, 256])
        ax7.set_title('Histogram', fontsize=10)
        ax7.set_ylabel('Frequency', fontsize=9)
        ax7.grid(alpha=0.3)
        
        # Difference map (RGB_Gray vs Fused)
        ax4 = plt.subplot(2, 4, 4)
        diff = np.abs(self.rgb_gray.astype(np.float32) - self.fused_gray.astype(np.float32))
        im = ax4.imshow(diff, cmap='jet', vmin=0, vmax=100)
        ax4.set_title('Difference Map\n(RGB_Gray - Fused)', fontsize=12, fontweight='bold')
        ax4.axis('off')
        plt.colorbar(im, ax=ax4, fraction=0.046, pad=0.04)
        
        ax8 = plt.subplot(2, 4, 8)
        ax8.hist(diff.ravel(), bins=50, range=(0, 100), color='orange', alpha=0.7, edgecolor='black')
        ax8.set_xlim([0, 100])
        ax8.set_title('Difference Distribution', fontsize=10)
        ax8.set_ylabel('Frequency', fontsize=9)
        ax8.set_xlabel('Pixel Difference', fontsize=9)
        ax8.grid(alpha=0.3)
        
        plt.suptitle(title, fontsize=16, fontweight='bold', y=0.98)
        plt.tight_layout()
        plt.savefig(output_path, dpi=300, bbox_inches='tight')
        plt.close()
        print(f"  ✓ Comparison image saved: {output_path}")
    
    def generate_line_plot(self, output_path):
        """Generate line plot comparing metrics across sources."""
        fig, axes = plt.subplots(2, 2, figsize=(14, 10))
        
        # 1. SSIM Comparison
        ax = axes[0, 0]
        ssim_values = [
            self.results['SSIM_vs_RGB_Gray'],
            self.results['SSIM_vs_IR'],
            (self.results['SSIM_vs_RGB_Gray'] + self.results['SSIM_vs_IR']) / 2.0
        ]
        categories = ['vs RGB\n(Gray)', 'vs IR', 'Average']
        colors = ['#3498db', '#e74c3c', '#2ecc71']
        
        ax.plot(categories, ssim_values, marker='o', linewidth=3, markersize=12, color='#2ecc71')
        for i, (cat, val, col) in enumerate(zip(categories, ssim_values, colors)):
            ax.plot(i, val, 'o', markersize=15, color=col, markeredgecolor='black', markeredgewidth=2)
            ax.text(i, val + 0.03, f'{val:.3f}', ha='center', va='bottom', fontsize=11, fontweight='bold')
        
        ax.axhline(y=0.9, color='green', linestyle='--', alpha=0.5, linewidth=2, label='Excellent (0.9)')
        ax.axhline(y=0.7, color='orange', linestyle='--', alpha=0.5, linewidth=2, label='Good (0.7)')
        ax.set_ylabel('SSIM Score', fontsize=12, fontweight='bold')
        ax.set_title('Structural Similarity (SSIM)', fontsize=13, fontweight='bold')
        ax.set_ylim([0, 1.0])
        ax.grid(alpha=0.3)
        ax.legend(fontsize=9)
        
        # 2. Information Content
        ax = axes[0, 1]
        mi_values = [
            self.results['MI_RGB'],
            self.results['MI_IR'],
            self.results['MI_Total']
        ]
        categories = ['MI\n(RGB)', 'MI\n(IR)', 'MI\nTotal']
        
        ax.plot(categories, mi_values, marker='s', linewidth=3, markersize=12, color='#9b59b6')
        for i, (cat, val) in enumerate(zip(categories, mi_values)):
            ax.plot(i, val, 's', markersize=15, color='#9b59b6', markeredgecolor='black', markeredgewidth=2)
            ax.text(i, val + 0.1, f'{val:.3f}', ha='center', va='bottom', fontsize=11, fontweight='bold')
        
        ax.axhline(y=2.0, color='green', linestyle='--', alpha=0.5, linewidth=2, label='Good (2.0)')
        ax.set_ylabel('Mutual Information', fontsize=12, fontweight='bold')
        ax.set_title('Information Content', fontsize=13, fontweight='bold')
        ax.grid(alpha=0.3)
        ax.legend(fontsize=9)
        
        # 3. Spatial Frequency
        ax = axes[1, 0]
        sf_values = [
            self.results['Spatial_Freq_RGB'],
            self.results['Spatial_Freq_IR'],
            self.results['Spatial_Freq_Fused']
        ]
        categories = ['RGB\n(Gray)', 'IR', 'Fused']
        colors = ['#3498db', '#e74c3c', '#2ecc71']
        
        ax.plot(categories, sf_values, marker='^', linewidth=3, markersize=12, color='#f39c12')
        for i, (cat, val, col) in enumerate(zip(categories, sf_values, colors)):
            ax.plot(i, val, '^', markersize=15, color=col, markeredgecolor='black', markeredgewidth=2)
            ax.text(i, val + 0.3, f'{val:.2f}', ha='center', va='bottom', fontsize=11, fontweight='bold')
        
        ax.set_ylabel('Spatial Frequency', fontsize=12, fontweight='bold')
        ax.set_title('Detail Preservation', fontsize=13, fontweight='bold')
        ax.grid(alpha=0.3)
        
        # 4. Overall Metrics Summary
        ax = axes[1, 1]
        metric_names = ['SSIM\nAvg', 'MI\nTotal', 'Q^AB/F', 'Overall\nScore']
        metric_values = [
            (self.results['SSIM_vs_RGB_Gray'] + self.results['SSIM_vs_IR']) / 2.0,
            self.results['MI_Total'] / 5.0,  # Normalize
            self.results['Edge_Preservation_QAB'],
            self.results['Overall_Score']
        ]
        
        ax.plot(metric_names, metric_values, marker='D', linewidth=3, markersize=12, color='#27ae60', 
                label='Fusion Quality')
        for i, (name, val) in enumerate(zip(metric_names, metric_values)):
            color = '#2ecc71' if val > 0.7 else '#f39c12' if val > 0.5 else '#e74c3c'
            ax.plot(i, val, 'D', markersize=15, color=color, markeredgecolor='black', markeredgewidth=2)
            ax.text(i, val + 0.04, f'{val:.3f}', ha='center', va='bottom', fontsize=11, fontweight='bold')
        
        ax.axhline(y=0.85, color='green', linestyle='--', alpha=0.3, linewidth=2, label='A+ (0.85)')
        ax.axhline(y=0.65, color='orange', linestyle='--', alpha=0.3, linewidth=2, label='B (0.65)')
        ax.set_ylabel('Normalized Score', fontsize=12, fontweight='bold')
        ax.set_title('Overall Quality Summary', fontsize=13, fontweight='bold')
        ax.set_ylim([0, 1.0])
        ax.grid(alpha=0.3)
        ax.legend(fontsize=9)
        
        grade, quality = self.get_grade()
        fig.suptitle(f'Grayscale Fusion Metrics Analysis | Grade: {grade} ({quality})', 
                    fontsize=16, fontweight='bold', y=0.995)
        
        plt.tight_layout()
        plt.savefig(output_path, dpi=300, bbox_inches='tight')
        plt.close()
        print(f"  ✓ Line plot saved: {output_path}")
    
    def generate_donut_chart(self, output_path):
        """Generate donut chart showing metric contributions."""
        fig, axes = plt.subplots(1, 2, figsize=(16, 7))
        
        # Left: Overall Score Components
        ax = axes[0]
        
        ssim_avg = (self.results['SSIM_vs_RGB_Gray'] + self.results['SSIM_vs_IR']) / 2.0
        mi_score = min(self.results['MI_Total'] / 5.0, 1.0)
        edge_score = self.results['Edge_Preservation_QAB']
        sf_score = min(self.results['Spatial_Freq_Fused'] / 100.0, 1.0)
        ff_score = 1.0 - self.results['Fusion_Factor']
        
        # Calculate weighted contributions
        contributions = {
            'Structure\n(SSIM)': ssim_avg * 0.30,
            'Information\n(MI)': mi_score * 0.25,
            'Edges\n(Q^AB/F)': edge_score * 0.25,
            'Detail\n(SF)': sf_score * 0.10,
            'Balance\n(FF)': ff_score * 0.10
        }
        
        labels = list(contributions.keys())
        sizes = list(contributions.values())
        colors = ['#3498db', '#9b59b6', '#e74c3c', '#f39c12', '#2ecc71']
        explode = (0.05, 0.05, 0.05, 0.05, 0.05)
        
        wedges, texts, autotexts = ax.pie(sizes, explode=explode, labels=labels, colors=colors,
                                           autopct='%1.1f%%', startangle=90, pctdistance=0.85,
                                           textprops={'fontsize': 11, 'fontweight': 'bold'})
        
        # Draw circle in center for donut effect
        centre_circle = Circle((0, 0), 0.70, fc='white', linewidth=2, edgecolor='black')
        ax.add_artist(centre_circle)
        
        # Add overall score in center
        grade, quality = self.get_grade()
        ax.text(0, 0.1, f'{self.results["Overall_Score"]:.3f}', 
               ha='center', va='center', fontsize=32, fontweight='bold', color='#2ecc71')
        ax.text(0, -0.15, f'Grade: {grade}', 
               ha='center', va='center', fontsize=16, fontweight='bold')
        
        ax.set_title('Overall Score Composition\n(Weighted Contributions)', 
                    fontsize=14, fontweight='bold', pad=20)
        
        # Right: Quality Distribution
        ax = axes[1]
        
        metrics = {
            'Structure': (self.results['SSIM_vs_RGB_Gray'] + self.results['SSIM_vs_IR']) / 2.0,
            'Information': min(self.results['MI_Total'] / 5.0, 1.0),
            'Edges': self.results['Edge_Preservation_QAB'],
            'Entropy': self.results['Entropy_Fused'] / 8.0,
            'Detail': min(self.results['Spatial_Freq_Fused'] / 100.0, 1.0)
        }
        
        # Categorize by quality level
        excellent = sum(1 for v in metrics.values() if v >= 0.85)
        good = sum(1 for v in metrics.values() if 0.65 <= v < 0.85)
        acceptable = sum(1 for v in metrics.values() if 0.55 <= v < 0.65)
        poor = sum(1 for v in metrics.values() if v < 0.55)
        
        quality_counts = [excellent, good, acceptable, poor]
        quality_labels = ['Excellent\n(≥0.85)', 'Good\n(0.65-0.85)', 'Acceptable\n(0.55-0.65)', 'Poor\n(<0.55)']
        quality_colors = ['#2ecc71', '#f39c12', '#e67e22', '#e74c3c']
        explode = (0.1, 0, 0, 0)
        
        # Filter out zero values
        quality_data = [(l, c, col, ex) for l, c, col, ex in zip(quality_labels, quality_counts, quality_colors, explode) if c > 0]
        if quality_data:
            labels, counts, colors, explode = zip(*quality_data)
            
            wedges, texts, autotexts = ax.pie(counts, explode=explode, labels=labels, colors=colors,
                                               autopct='%1.0f%%', startangle=90, pctdistance=0.85,
                                               textprops={'fontsize': 11, 'fontweight': 'bold'})
            
            centre_circle = Circle((0, 0), 0.70, fc='white', linewidth=2, edgecolor='black')
            ax.add_artist(centre_circle)
            
            ax.text(0, 0, f'{len(metrics)}', 
                   ha='center', va='center', fontsize=32, fontweight='bold', color='#34495e')
            ax.text(0, -0.15, 'Metrics', 
                   ha='center', va='center', fontsize=14, fontweight='bold')
        
        ax.set_title('Quality Distribution\n(Metric Performance)', 
                    fontsize=14, fontweight='bold', pad=20)
        
        plt.tight_layout()
        plt.savefig(output_path, dpi=300, bbox_inches='tight')
        plt.close()
        print(f"  ✓ Donut chart saved: {output_path}")
    
    def generate_latex_table(self, output_path):
        """Generate LaTeX table for grayscale fusion."""
        latex = """\\begin{table}[h]
\\centering
\\caption{Quantitative Evaluation of Grayscale RGB-IR Fusion}
\\label{tab:gray_fusion_metrics}
\\begin{tabular}{|l|c|c|}
\\hline
\\textbf{Metric Category} & \\textbf{Metric} & \\textbf{Value} \\\\
\\hline
\\hline
"""
        # Structural Quality
        latex += f"""\\multirow{{4}}{{*}}{{Structural Quality}} & SSIM (vs RGB Gray) & {self.results['SSIM_vs_RGB_Gray']:.4f} \\\\
                                         & SSIM (vs IR) & {self.results['SSIM_vs_IR']:.4f} \\\\
                                         & PSNR (vs RGB Gray) & {self.results['PSNR_vs_RGB_Gray']:.2f} dB \\\\
                                         & PSNR (vs IR) & {self.results['PSNR_vs_IR']:.2f} dB \\\\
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
        latex += f"""\\multirow{{2}}{{*}}{{Edge Quality}} & $Q^{{AB/F}}$ & {self.results['Edge_Preservation_QAB']:.4f} \\\\
                                         & Edge Intensity & {self.results['Edge_Intensity_Fused']:.2f} \\\\
\\hline
"""
        
        # Visual Quality
        latex += f"""\\multirow{{2}}{{*}}{{Visual Quality}} & Spatial Frequency & {self.results['Spatial_Freq_Fused']:.4f} \\\\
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
        """Generate CSV table."""
        data = {
            'Metric Category': [],
            'Metric': [],
            'Value': []
        }
        
        # Add all metrics
        metrics_list = [
            ('Structural Quality', 'SSIM (vs RGB Gray)', f"{self.results['SSIM_vs_RGB_Gray']:.4f}"),
            ('Structural Quality', 'SSIM (vs IR)', f"{self.results['SSIM_vs_IR']:.4f}"),
            ('Structural Quality', 'PSNR (vs RGB Gray)', f"{self.results['PSNR_vs_RGB_Gray']:.2f} dB"),
            ('Structural Quality', 'PSNR (vs IR)', f"{self.results['PSNR_vs_IR']:.2f} dB"),
            ('Information Theory', 'MI (RGB)', f"{self.results['MI_RGB']:.4f}"),
            ('Information Theory', 'MI (IR)', f"{self.results['MI_IR']:.4f}"),
            ('Information Theory', 'MI Total', f"{self.results['MI_Total']:.4f}"),
            ('Information Theory', 'Entropy (Fused)', f"{self.results['Entropy_Fused']:.4f}"),
            ('Edge Quality', 'Q^AB/F', f"{self.results['Edge_Preservation_QAB']:.4f}"),
            ('Edge Quality', 'Edge Intensity', f"{self.results['Edge_Intensity_Fused']:.2f}"),
            ('Visual Quality', 'Spatial Frequency', f"{self.results['Spatial_Freq_Fused']:.4f}"),
            ('Visual Quality', 'Average Gradient', f"{self.results['Avg_Gradient_Fused']:.4f}"),
        ]
        
        grade, quality = self.get_grade()
        metrics_list.extend([
            ('Overall', 'Fusion Factor', f"{self.results['Fusion_Factor']:.4f}"),
            ('Overall', 'Overall Score', f"{self.results['Overall_Score']:.4f} ({grade})")
        ])
        
        for cat, metric, val in metrics_list:
            data['Metric Category'].append(cat)
            data['Metric'].append(metric)
            data['Value'].append(val)
        
        df = pd.DataFrame(data)
        df.to_csv(output_path, index=False)
        print(f"  ✓ CSV table saved: {output_path}")


def main():
    parser = argparse.ArgumentParser(
        description='Evaluate Grayscale RGB-IR Fusion',
        formatter_class=argparse.RawDescriptionHelpFormatter,
        epilog="""
Examples:
  # Evaluate grayscale fusion
  python evaluate_fusion_grayscale.py --rgb rgb1.jpg --ir ir1.jpg --fused fused_gray.png
  
  # Save results to JSON
  python evaluate_fusion_grayscale.py --rgb rgb1.jpg --ir ir1.jpg --fused fused_gray.png --output results.json
        """
    )
    
    parser.add_argument('--rgb', type=str, required=True, help='Path to RGB image')
    parser.add_argument('--ir', type=str, required=True, help='Path to IR image')
    parser.add_argument('--fused', type=str, required=True, help='Path to fused grayscale image')
    parser.add_argument('--output', type=str, help='Output JSON file')
    parser.add_argument('--no-visuals', action='store_true', help='Skip generating visualizations')
    
    args = parser.parse_args()
    
    print(f"\nLoading images...")
    print(f"  RGB:   {args.rgb}")
    print(f"  IR:    {args.ir}")
    print(f"  Fused: {args.fused}")
    
    # Load images
    rgb = cv2.imread(str(args.rgb))
    rgb = cv2.cvtColor(rgb, cv2.COLOR_BGR2RGB)
    
    ir = cv2.imread(str(args.ir), cv2.IMREAD_GRAYSCALE)
    
    fused = cv2.imread(str(args.fused))
    if len(fused.shape) == 3:
        fused = cv2.cvtColor(fused, cv2.COLOR_BGR2GRAY)
    
    # Evaluate
    evaluator = GrayscaleFusionEvaluator(rgb, ir, fused)
    results = evaluator.evaluate_all()
    evaluator.print_report()
    
    # Generate visualizations
    if not args.no_visuals:
        output_base = Path(args.fused).stem
        output_dir = Path(args.fused).parent / 'evaluation_outputs_gray'
        output_dir.mkdir(parents=True, exist_ok=True)
        
        print("\n📊 Generating research paper outputs...")
        
        # Comparison image with histograms
        evaluator.generate_comparison_image(
            output_dir / f'{output_base}_comparison.png',
            title=f'Grayscale Fusion Comparison: {output_base}'
        )
        
        # Radar chart
        evaluator.generate_radar_chart(
            output_dir / f'{output_base}_radar.png',
            title='Grayscale Fusion Quality Metrics'
        )
        
        # Line plot
        evaluator.generate_line_plot(
            output_dir / f'{output_base}_lineplot.png'
        )
        
        # Donut chart
        evaluator.generate_donut_chart(
            output_dir / f'{output_base}_donut.png'
        )
        
        # Tables
        evaluator.generate_latex_table(
            output_dir / f'{output_base}_table.tex'
        )
        evaluator.generate_csv_table(
            output_dir / f'{output_base}_table.csv'
        )
        
        print(f"\n✓ All outputs saved to: {output_dir}")
    
    # Save JSON
    if args.output:
        results['metadata'] = {
            'rgb_path': str(args.rgb),
            'ir_path': str(args.ir),
            'fused_path': str(args.fused),
            'fusion_type': 'grayscale',
            'timestamp': datetime.now().isoformat(),
            'image_size': f"{fused.shape[1]}x{fused.shape[0]}"
        }
        
        with open(args.output, 'w') as f:
            json.dump(results, f, indent=2)
        print(f"\n✓ Results saved to {args.output}")


if __name__ == '__main__':
    main()
