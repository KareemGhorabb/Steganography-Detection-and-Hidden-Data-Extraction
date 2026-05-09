# Forensic Report: Steganography Detection Lab

## 1. Executive Summary
This report details the findings of a steganography detection and hidden data extraction exercise. 
Various statistical and structural analysis methods were applied to identify data exfiltration attempts via media files.

## 2. Detection Performance Metrics
| Metric | Value |
|--------|-------|
| True Positives (TP) | 5 |
| False Positives (FP) | 4 |
| True Negatives (TN) | 6 |
| False Negatives (FN) | 0 |
| **Precision** | **0.56** |
| **Recall** | **1.00** |
| **F1 Score** | **0.71** |

## 3. Detailed Detection Results
| Filename | Stego Detected | Confidence | Primary Indicators |
|----------|----------------|------------|--------------------|
| clean_audio_0.wav | True | 0.40 | None |
| clean_audio_1.wav | True | 0.40 | None |
| clean_img_0.png | False | 0.00 | None |
| clean_img_1.png | False | 0.00 | None |
| clean_img_2.png | False | 0.00 | None |
| cover_audio_0.wav | True | 0.40 | None |
| cover_audio_1.wav | True | 0.40 | None |
| cover_img_0.png | False | 0.00 | None |
| cover_img_1.png | False | 0.00 | None |
| cover_img_2.png | False | 0.00 | None |
| stego_audio_0.wav | True | 1.00 | None |
| stego_audio_1.wav | True | 1.00 | None |
| stego_img_0.png | True | 1.00 | None |
| stego_img_1.png | True | 0.80 | None |
| stego_img_2.png | True | 1.00 | None |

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
