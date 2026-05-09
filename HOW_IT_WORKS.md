# How It Works: Under the Hood of the Steganography Lab

This document explains the technical implementation and forensic logic behind each module in this project.

## 1. Data Embedding (The "Attacker" Phase)
The project uses **LSB (Least Significant Bit) Substitution**.

*   **Images (PNG/BMP)**: Every pixel in an RGB image consists of 3 bytes (Red, Green, Blue). Each byte has a value from 0-255. In binary, the number 255 is `11111111`. If we change the very last bit (the LSB), the value becomes 254 (`11111110`). This change is so subtle that the human eye cannot detect the difference in color.
*   **Audio (WAV)**: Similar to images, we modify the LSB of the 16-bit PCM samples. 
*   **The Protocol**: We don't just hide raw text. We first embed a **32-bit length prefix** so the extractor knows exactly how many bits to read, avoiding "junk" data at the end of the extraction.

## 2. Detection (The "Forensics" Phase)
Detecting steganography is about finding statistical "unnaturalness."

### A. Chi-Square Statistical Test
In natural images, "Pairs of Values" (PoVs) like 254 and 255 usually have slightly different frequencies. However, LSB embedding acts like a "randomizer." Over a large number of pixels, it tends to **equalize** the frequency of these pairs. 
*   **Logic**: We count how many times each pixel value appears and compare it to the "expected" frequency if they were perfectly balanced. A low Chi-square statistic (high p-value) suggests the image has been tampered with.

### B. RS (Regular-Singular) Analysis
This is a more advanced structural test. It groups pixels and applies a "flipping function."
*   **Regular (R)**: Flipping the LSB increases the "noise" (roughness) of the group.
*   **Singular (S)**: Flipping the LSB decreases the "noise."
*   In natural images, $R$ is significantly larger than $S$. In stego-images, the gap between $R$ and $S$ narrows significantly because the LSBs are already essentially random.

### C. Shannon Entropy
Entropy measures "randomness" or "information density."
*   A clean image with a smooth gradient has low entropy.
*   Encrypted data or randomized LSBs have very high entropy (approaching 8.0 bits per byte).
*   The script flags any file where the byte distribution is "too random" for its file type.

### D. Audio FFT (Fast Fourier Transform)
We convert the audio from the time domain (waves) to the frequency domain (spectrum).
*   LSB changes in a smooth sine wave introduce "high-frequency noise."
*   By calculating the ratio of energy in the high-frequency spectrum vs. the base frequency, we can detect the "static" left behind by the embedding process.

## 3. Extraction (The "Recovery" Phase)
The extraction module is a mirror of the embedding process:
1.  Open the file and convert it to a raw bitstream of LSBs.
2.  Read the first 32 bits to determine the `payload_length`.
3.  Read exactly `payload_length` bits from the remaining stream.
4.  Group the bits into 8-bit bytes and convert them back to ASCII characters.

## 4. Reporting (The "Analysis" Phase)
The report generator compares the **Detection Results** against the **Ground Truth Manifest**.
*   **True Positive (TP)**: We correctly identified a stego file.
*   **False Positive (FP)**: We flagged a clean file as stego (often happens in very noisy or complex images).
*   **Precision/Recall**: These metrics tell us how "noisy" our detector is and how many hidden messages we actually caught.

---
*This lab demonstrates that digital media is not just a carrier of sights and sounds, but a complex data structure that leaves statistical footprints when modified.*
