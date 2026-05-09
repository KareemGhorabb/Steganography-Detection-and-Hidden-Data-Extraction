import json
import os

def calculate_metrics(detection_results, manifest):
    """Calculates TP, FP, TN, FN, Precision, Recall, F1."""
    tp = fp = tn = fn = 0
    
    manifest_dict = {item["filename"]: item["is_stego"] for item in manifest}
    
    for res in detection_results:
        fname = res["filename"]
        actual = manifest_dict.get(fname, False)
        predicted = res["stego_detected"]
        
        if actual and predicted:
            tp += 1
        elif not actual and predicted:
            fp += 1
        elif not actual and not predicted:
            tn += 1
        elif actual and not predicted:
            fn += 1
            
    precision = tp / (tp + fp) if (tp + fp) > 0 else 0
    recall = tp / (tp + fn) if (tp + fn) > 0 else 0
    f1 = 2 * (precision * recall) / (precision + recall) if (precision + recall) > 0 else 0
    
    return {
        "TP": tp, "FP": fp, "TN": tn, "FN": fn,
        "Precision": precision, "Recall": recall, "F1": f1
    }

def generate_markdown_report(metrics, detection_results, output_path):
    """Generates a professional Markdown forensic report."""
    
    md_content = f"""# Forensic Report: Steganography Detection Lab

## 1. Executive Summary
This report details the findings of a steganography detection and hidden data extraction exercise. 
Various statistical and structural analysis methods were applied to identify data exfiltration attempts via media files.

## 2. Detection Performance Metrics
| Metric | Value |
|--------|-------|
| True Positives (TP) | {metrics['TP']} |
| False Positives (FP) | {metrics['FP']} |
| True Negatives (TN) | {metrics['TN']} |
| False Negatives (FN) | {metrics['FN']} |
| **Precision** | **{metrics['Precision']:.2f}** |
| **Recall** | **{metrics['Recall']:.2f}** |
| **F1 Score** | **{metrics['F1']:.2f}** |

## 3. Detailed Detection Results
| Filename | Stego Detected | Confidence | Primary Indicators |
|----------|----------------|------------|--------------------|
"""
    for res in detection_results:
        indicators = ", ".join([m["method"] for m in res["methods"] if ("p_value" in m and m["p_value"] > 0.9) or ("high_freq_ratio" in m and m["high_freq_ratio"] > 0.01)])
        if not indicators: indicators = "None"
        md_content += f"| {res['filename']} | {res['stego_detected']} | {res['confidence_score']:.2f} | {indicators} |\n"

    md_content += """
## 4. Algorithm Analysis

### 4.1 LSB (Least Significant Bit) Substitution
LSB steganography hides data by replacing the least significant bit of pixel or sample values. While visually/audibly imperceptible, it alters the statistical properties of the carrier.

### 4.2 Chi-Square Statistical Test
This test detects "Pairs of Values" (PoVs) equalization. In natural images, the frequency of adjacent pixel values (e.g., 2k and 2k+1) is usually distinct. LSB substitution tends to equalize these frequencies, making the p-value approach 1.0.

### 4.3 RS (Regular-Singular) Analysis
RS analysis measures the correlation between the LSB and other bit planes. It uses a "smoothness" function to determine if flipping the LSB creates an expected (Regular) or unexpected (Singular) change in noise.

### 4.4 Entropy Analysis
High entropy (near 8.0 bits per byte) often indicates compressed or encrypted data. Natural images have varying entropy, but a sudden spike in entropy within a file can be a strong indicator of hidden payloads.

## 5. Visual Evidence
Refer to the `output/visualizations/` directory for bit-plane analysis and histogram comparisons.
- **LSB Layer Visualization**: Shows noise patterns where data is hidden.
- **Histogram Comparison**: Visualizes the subtle shifts in pixel distribution caused by embedding.

## 6. Recommendations
1. **Always verify with multiple tools**: Statistical tests can have false positives in highly textured images.
2. **Look for metadata anomalies**: Sometimes the easiest way to detect steganography is through unusual file sizes or modified timestamps.
3. **Use active wardens**: For critical systems, normalize all incoming media files (e.g., re-compressing images) to destroy potential LSB payloads.

---
*Report generated automatically by Steganography Detection Lab Engine.*
"""
    with open(output_path, "w") as f:
        f.write(md_content)

def main():
    print("Generating forensic report...")
    
    # Load data
    with open("output/detection_report.json", "r") as f:
        detection_results = json.load(f)
    with open("dataset/manifest.json", "r") as f:
        manifest = json.load(f)
        
    metrics = calculate_metrics(detection_results, manifest)
    generate_markdown_report(metrics, detection_results, "output/forensic_report.md")
    
    print("Forensic report generated: output/forensic_report.md")

if __name__ == "__main__":
    main()
