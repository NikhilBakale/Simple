"""
Batch grayscale evaluation for multiple fusion techniques with paper-ready outputs.

What this script adds:
- Multi-image evaluation per technique in one run
- Grayscale fused output export for all evaluated images
- Histogram panel similar to requested layout
- Table outputs for SSIM, MI, QAB/F, histogram fidelity, and more
- Optional person-count comparison (RGB vs IR vs Fused)

Example:
  python 05_Research_Evaluation/paper_batch_grayscale_eval.py \
    --output_dir 05_Research_Evaluation/results/paper_batch_apr23 \
    --enable_object_detection \
    --max_images_per_technique 20
"""

from __future__ import annotations

import argparse
import json
from dataclasses import asdict
from pathlib import Path
from typing import Dict, List, Optional, Tuple

import cv2
import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np
import pandas as pd

from research_fusion_evaluation import (
    ResearchEvaluator,
    SourceIndex,
    histogram_prob,
    infer_method_label,
    load_gray_image,
    resize_like,
)


DEFAULT_TECHNIQUES = {
    "edge": ("01_Edge_Feature_Fusion/outputs", "*fused*.png"),
    "segment": ("02_Segment_Feature_Fusion/outputs", "*fused*.png"),
    "sift": ("03_SIFT_Feature_Fusion/outputs", "*fused*.png"),
    "deep": ("04_Deep_Feature_Fusion/outputs", "*fused*.png"),
}


class PersonCounter:
    """Simple pedestrian counter for comparative object-count trends."""

    def __init__(self) -> None:
        self.hog = cv2.HOGDescriptor()
        self.hog.setSVMDetector(cv2.HOGDescriptor_getDefaultPeopleDetector())
        self.clahe = cv2.createCLAHE(clipLimit=2.5, tileGridSize=(8, 8))

    def count_people(self, gray_u8: np.ndarray) -> int:
        # CLAHE improves contrast in IR/fused grayscale scenes.
        proc = self.clahe.apply(gray_u8)
        rects, _ = self.hog.detectMultiScale(
            proc,
            winStride=(8, 8),
            padding=(8, 8),
            scale=1.05,
            hitThreshold=0.0,
        )
        return int(len(rects))


def safe_load_fused_gray(path: Path) -> np.ndarray:
    img = cv2.imread(str(path), cv2.IMREAD_UNCHANGED)
    if img is None:
        raise ValueError(f"Could not load fused image: {path}")
    if img.ndim == 2:
        return img.astype(np.uint8)
    return cv2.cvtColor(img, cv2.COLOR_BGR2GRAY).astype(np.uint8)


def generate_histogram_panel(
    rgb_gray: np.ndarray,
    ir_gray: np.ndarray,
    fused_gray: np.ndarray,
    paper_score: float,
    output_path: Path,
    title: str,
) -> None:
    fig = plt.figure(figsize=(16, 10))

    # Row 1 images
    ax1 = plt.subplot(2, 4, 1)
    ax1.imshow(rgb_gray, cmap="gray", vmin=0, vmax=255)
    ax1.set_title("RGB (Grayscale)", fontsize=12, fontweight="bold")
    ax1.axis("off")

    ax2 = plt.subplot(2, 4, 2)
    ax2.imshow(ir_gray, cmap="gray", vmin=0, vmax=255)
    ax2.set_title("IR (Natural)", fontsize=12, fontweight="bold")
    ax2.axis("off")

    ax3 = plt.subplot(2, 4, 3)
    ax3.imshow(fused_gray, cmap="gray", vmin=0, vmax=255)
    ax3.set_title(f"Fused Result\nScore: {paper_score:.3f}", fontsize=12, fontweight="bold", color="green")
    ax3.axis("off")

    diff = np.abs(rgb_gray.astype(np.float32) - fused_gray.astype(np.float32))
    ax4 = plt.subplot(2, 4, 4)
    im = ax4.imshow(diff, cmap="jet", vmin=0, vmax=100)
    ax4.set_title("Difference Map\n(RGB Gray - Fused)", fontsize=12, fontweight="bold")
    ax4.axis("off")
    plt.colorbar(im, ax=ax4, fraction=0.046, pad=0.04)

    # Row 2 histograms
    ax5 = plt.subplot(2, 4, 5)
    ax5.hist(rgb_gray.ravel(), bins=256, range=(0, 256), color="navy", alpha=0.85, edgecolor="black", linewidth=0.2)
    ax5.set_xlim([0, 256])
    ax5.set_title("Histogram", fontsize=10)
    ax5.set_ylabel("Frequency", fontsize=9)
    ax5.grid(alpha=0.25)

    ax6 = plt.subplot(2, 4, 6)
    ax6.hist(ir_gray.ravel(), bins=256, range=(0, 256), color="dimgray", alpha=0.85, edgecolor="black", linewidth=0.2)
    ax6.set_xlim([0, 256])
    ax6.set_title("Histogram", fontsize=10)
    ax6.set_ylabel("Frequency", fontsize=9)
    ax6.grid(alpha=0.25)

    ax7 = plt.subplot(2, 4, 7)
    ax7.hist(fused_gray.ravel(), bins=256, range=(0, 256), color="darkgreen", alpha=0.85, edgecolor="black", linewidth=0.2)
    ax7.set_xlim([0, 256])
    ax7.set_title("Histogram", fontsize=10)
    ax7.set_ylabel("Frequency", fontsize=9)
    ax7.grid(alpha=0.25)

    ax8 = plt.subplot(2, 4, 8)
    ax8.hist(diff.ravel(), bins=50, range=(0, 100), color="orange", alpha=0.85, edgecolor="black", linewidth=0.3)
    ax8.set_xlim([0, 100])
    ax8.set_title("Difference Distribution", fontsize=10)
    ax8.set_ylabel("Frequency", fontsize=9)
    ax8.set_xlabel("Pixel Difference", fontsize=9)
    ax8.grid(alpha=0.25)

    plt.suptitle(title, fontsize=16, fontweight="bold", y=0.98)
    plt.tight_layout()
    plt.savefig(output_path, dpi=300, bbox_inches="tight")
    plt.close(fig)


def find_fused_files(folder: Path, pattern: str) -> List[Path]:
    return sorted([p for p in folder.glob(pattern) if p.is_file() and p.suffix.lower() in {".jpg", ".jpeg", ".png", ".bmp", ".tif", ".tiff"}])


def write_summary_tables(df: pd.DataFrame, output_dir: Path) -> None:
    df.to_csv(output_dir / "all_images_metrics.csv", index=False, float_format="%.6f")

    num_cols = [
        "ssim_vs_rgb_gray",
        "ssim_vs_ir",
        "mi_total",
        "edge_preservation_qabf",
        "hist_corr_ir",
        "hist_intersection_ir",
        "hist_bhattacharyya_ir",
        "hist_chisq_ir",
        "hist_cdf_rmse_ir",
        "hist_ks_ir",
        "ir_hist_faithfulness",
        "paper_score",
    ]

    grouped = df.groupby("technique")[num_cols].agg(["mean", "std", "min", "max"])
    grouped.to_csv(output_dir / "technique_summary_stats.csv", float_format="%.6f")

    # Flat mean table for quick paper insertion.
    mean_table = df.groupby("technique")[num_cols].mean().reset_index()
    mean_table.to_csv(output_dir / "technique_mean_table.csv", index=False, float_format="%.6f")

    latex = []
    latex.append("\\begin{table}[h]")
    latex.append("\\centering")
    latex.append("\\caption{Technique-wise Mean Evaluation on Multiple Images}")
    latex.append("\\label{tab:technique_mean_eval}")
    latex.append("\\resizebox{\\textwidth}{!}{%")
    latex.append("\\begin{tabular}{|l|c|c|c|c|c|c|}")
    latex.append("\\hline")
    latex.append("Technique & SSIM$_{IR}$ & MI$_{Total}$ & Q$^{AB/F}$ & HistCorr & HistScore & PaperScore \\\\")
    latex.append("\\hline")

    for _, row in mean_table.iterrows():
        latex.append(
            f"{row['technique']} & {row['ssim_vs_ir']:.4f} & {row['mi_total']:.4f} & {row['edge_preservation_qabf']:.4f} & "
            f"{row['hist_corr_ir']:.4f} & {row['ir_hist_faithfulness']:.4f} & {row['paper_score']:.4f} \\\\"
        )

    latex.append("\\hline")
    latex.append("\\end{tabular}%")
    latex.append("}")
    latex.append("\\end{table}")
    (output_dir / "technique_mean_table.tex").write_text("\n".join(latex), encoding="utf-8")


def plot_technique_comparison(df: pd.DataFrame, output_dir: Path) -> None:
    means = df.groupby("technique")[["paper_score", "ir_hist_faithfulness", "ssim_vs_ir", "mi_total"]].mean().reset_index()

    fig, axes = plt.subplots(2, 2, figsize=(13, 9))

    metrics = [
        ("paper_score", "Paper Score"),
        ("ir_hist_faithfulness", "IR Histogram Faithfulness"),
        ("ssim_vs_ir", "SSIM vs IR"),
        ("mi_total", "MI Total"),
    ]

    for ax, (col, title) in zip(axes.ravel(), metrics):
        ax.bar(means["technique"], means[col], color=["#2874A6", "#7D3C98", "#117A65", "#B9770E"], edgecolor="black", alpha=0.85)
        ax.set_title(title, fontweight="bold")
        ax.grid(axis="y", alpha=0.3)
        for i, v in enumerate(means[col].to_list()):
            ax.text(i, v, f"{v:.3f}", ha="center", va="bottom", fontsize=9)

    fig.suptitle("Technique-wise Multi-image Comparison", fontsize=15, fontweight="bold")
    fig.tight_layout()
    fig.savefig(output_dir / "technique_comparison.png", dpi=300, bbox_inches="tight")
    plt.close(fig)


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(description="Batch grayscale paper evaluation for all techniques")
    parser.add_argument("--output_dir", type=str, default="05_Research_Evaluation/results/paper_batch")
    parser.add_argument("--rgb_dirs", nargs="+", default=["RGB", ".", "01_Edge_Feature_Fusion", "02_Segment_Feature_Fusion", "03_SIFT_Feature_Fusion", "04_Deep_Feature_Fusion"])
    parser.add_argument("--ir_dirs", nargs="+", default=["IR", ".", "01_Edge_Feature_Fusion", "02_Segment_Feature_Fusion", "03_SIFT_Feature_Fusion", "04_Deep_Feature_Fusion"])
    parser.add_argument("--max_images_per_technique", type=int, default=0, help="0 = all")
    parser.add_argument("--enable_object_detection", action="store_true")
    parser.add_argument("--save_grayscale_fused", action="store_true", help="Save grayscale fused images")
    parser.add_argument("--panel_images_per_technique", type=int, default=8, help="How many histogram panels per technique")
    return parser.parse_args()


def main() -> None:
    args = parse_args()
    root = Path.cwd()
    output_dir = (root / args.output_dir).resolve()
    output_dir.mkdir(parents=True, exist_ok=True)

    rgb_dirs = [(root / p).resolve() for p in args.rgb_dirs]
    ir_dirs = [(root / p).resolve() for p in args.ir_dirs]

    index = SourceIndex(rgb_dirs, ir_dirs)
    evaluator = ResearchEvaluator()
    detector = PersonCounter() if args.enable_object_detection else None

    rows: List[Dict[str, object]] = []
    skipped: List[Dict[str, str]] = []

    panel_root = output_dir / "histogram_panels"
    panel_root.mkdir(parents=True, exist_ok=True)

    gray_root = output_dir / "grayscale_fused"
    if args.save_grayscale_fused:
        gray_root.mkdir(parents=True, exist_ok=True)

    for technique, (rel_dir, pattern) in DEFAULT_TECHNIQUES.items():
        fused_dir = (root / rel_dir).resolve()
        if not fused_dir.exists():
            continue

        fused_files = find_fused_files(fused_dir, pattern)
        if args.max_images_per_technique > 0:
            fused_files = fused_files[: args.max_images_per_technique]

        panel_dir = panel_root / technique
        panel_dir.mkdir(parents=True, exist_ok=True)

        gray_dir = gray_root / technique if args.save_grayscale_fused else None
        if gray_dir is not None:
            gray_dir.mkdir(parents=True, exist_ok=True)

        panel_count = 0

        for fused_path in fused_files:
            pair = index.resolve_pair_for_fused(fused_path)
            if pair is None:
                skipped.append({"fused_path": str(fused_path), "reason": "No matching RGB/IR source pair found"})
                continue

            rgb_path, ir_path, pair_key = pair

            try:
                result = evaluator.evaluate_triplet(rgb_path, ir_path, fused_path)
                row = asdict(result)
                row["technique"] = technique
                row["fused_name"] = fused_path.name

                rgb_gray = cv2.cvtColor(cv2.imread(str(rgb_path), cv2.IMREAD_COLOR), cv2.COLOR_BGR2GRAY)
                ir_gray = load_gray_image(ir_path)
                fused_gray = safe_load_fused_gray(fused_path)

                # Align to fused shape for fair comparisons.
                h, w = fused_gray.shape[:2]
                rgb_gray = resize_like(rgb_gray, (h, w)).astype(np.uint8)
                ir_gray = resize_like(ir_gray, (h, w)).astype(np.uint8)

                if gray_dir is not None:
                    cv2.imwrite(str(gray_dir / f"{fused_path.stem}_gray.png"), fused_gray)

                if panel_count < args.panel_images_per_technique:
                    generate_histogram_panel(
                        rgb_gray,
                        ir_gray,
                        fused_gray,
                        paper_score=float(row["paper_score"]),
                        output_path=panel_dir / f"{fused_path.stem}_panel.png",
                        title=f"Grayscale Fusion Comparison: {fused_path.stem}",
                    )
                    panel_count += 1

                if detector is not None:
                    rgb_count = detector.count_people(rgb_gray)
                    ir_count = detector.count_people(ir_gray)
                    fused_count = detector.count_people(fused_gray)
                    row["objects_rgb"] = rgb_count
                    row["objects_ir"] = ir_count
                    row["objects_fused"] = fused_count
                    row["objects_gain_vs_rgb"] = fused_count - rgb_count
                    row["objects_gain_vs_ir"] = fused_count - ir_count

                rows.append(row)
            except Exception as exc:
                skipped.append({"fused_path": str(fused_path), "reason": str(exc)})

    if not rows:
        raise SystemExit("No valid results generated. Please check fused/source image matching.")

    df = pd.DataFrame(rows)
    df = df.sort_values(["technique", "paper_score"], ascending=[True, False]).reset_index(drop=True)

    write_summary_tables(df, output_dir)
    plot_technique_comparison(df, output_dir)

    if args.enable_object_detection:
        det_cols = ["technique", "pair_key", "fused_name", "objects_rgb", "objects_ir", "objects_fused", "objects_gain_vs_rgb", "objects_gain_vs_ir"]
        det_df = df[det_cols].copy()
        det_df.to_csv(output_dir / "object_detection_counts.csv", index=False)

        det_summary = det_df.groupby("technique")[["objects_rgb", "objects_ir", "objects_fused", "objects_gain_vs_rgb", "objects_gain_vs_ir"]].mean().reset_index()
        det_summary.to_csv(output_dir / "object_detection_summary.csv", index=False, float_format="%.4f")

    metadata = {
        "total_evaluated": int(len(df)),
        "total_skipped": int(len(skipped)),
        "techniques": list(DEFAULT_TECHNIQUES.keys()),
        "object_detection_enabled": bool(args.enable_object_detection),
        "save_grayscale_fused": bool(args.save_grayscale_fused),
    }

    (output_dir / "run_metadata.json").write_text(json.dumps(metadata, indent=2), encoding="utf-8")
    (output_dir / "skipped_items.json").write_text(json.dumps(skipped, indent=2), encoding="utf-8")

    # Quick markdown narrative for paper draft.
    lines = []
    lines.append("# Batch Grayscale Evaluation Summary")
    lines.append("")
    lines.append(f"- Total evaluated images: {len(df)}")
    lines.append(f"- Total skipped images: {len(skipped)}")
    lines.append("")

    means = df.groupby("technique")[["paper_score", "ir_hist_faithfulness", "ssim_vs_ir", "mi_total"]].mean().sort_values("paper_score", ascending=False)
    lines.append("## Technique-wise Mean Metrics")
    for tech, row in means.iterrows():
        lines.append(
            f"- {tech}: PaperScore={row['paper_score']:.4f}, HistScore={row['ir_hist_faithfulness']:.4f}, "
            f"SSIM_IR={row['ssim_vs_ir']:.4f}, MI_Total={row['mi_total']:.4f}"
        )

    if args.enable_object_detection and "objects_fused" in df.columns:
        lines.append("")
        lines.append("## Object Count Trend (Mean)")
        detm = df.groupby("technique")[["objects_rgb", "objects_ir", "objects_fused", "objects_gain_vs_rgb", "objects_gain_vs_ir"]].mean()
        for tech, row in detm.iterrows():
            lines.append(
                f"- {tech}: RGB={row['objects_rgb']:.2f}, IR={row['objects_ir']:.2f}, Fused={row['objects_fused']:.2f}, "
                f"Gain_vs_RGB={row['objects_gain_vs_rgb']:.2f}, Gain_vs_IR={row['objects_gain_vs_ir']:.2f}"
            )

    (output_dir / "paper_batch_summary.md").write_text("\n".join(lines), encoding="utf-8")

    print("=" * 72)
    print("BATCH GRAYSCALE EVALUATION COMPLETE")
    print("=" * 72)
    print(f"Evaluated: {len(df)}")
    print(f"Skipped: {len(skipped)}")
    print(f"Output directory: {output_dir}")


if __name__ == "__main__":
    main()
