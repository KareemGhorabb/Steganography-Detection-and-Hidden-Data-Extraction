# Steganography Detection and Hidden Data Extraction Lab

A hands-on cybersecurity forensics lab for simulating data exfiltration and performing steganalysis.

## 🚀 Overview
This project simulates an attacker hiding sensitive information inside images and audio files using LSB (Least Significant Bit) steganography. As a defender, you will use various statistical and signal processing techniques to detect, extract, and report on this hidden data.

### Features
- **Dataset Generation**: Creates synthetic clean and stego images/audio.
- **Statistical Detection**: Chi-square analysis and RS (Regular-Singular) steganalysis.
- **Structural Detection**: Shannon Entropy and FFT frequency analysis.
- **Data Extraction**: Automated LSB payload recovery.
- **Forensic Reporting**: Automated Markdown report with performance metrics (Precision, Recall, F1).
- **Visualization**: Bit-plane analysis and histogram comparisons.

## 🛠️ Setup

### Prerequisites
- Python 3.10+
- (Optional) `steghide` and `stegdetect` CLI tools for integration.

### Installation
1. Clone the repository or download the source.
2. Install dependencies:
   ```bash
   pip install -r requirements.txt
   ```

## 📋 Usage

### Run Full Pipeline
The easiest way to run the entire lab is using the main orchestrator:
```bash
python main.py
```

### Run Modules Individually
Each script is modular and can be run standalone:
- `python prepare_dataset.py`: Generates the `/dataset` folder.
- `python detect.py`: Runs detection and saves results to `output/detection_report.json`.
- `python extract.py`: Attempts to extract payloads from flagged files.
- `python visualize.py`: Generates charts in `output/visualizations/`.
- `python report_generator.py`: Compiles the final `output/forensic_report.md`.

## 📂 Project Structure
```text
steganography_lab/
├── main.py                  ← Orchestrates the full pipeline
├── prepare_dataset.py       ← Step 1: generate clean + stego files
├── detect.py                ← Step 2: run all detection methods
├── extract.py               ← Step 3: extract hidden content
├── tool_wrappers.py         ← Step 4: steghide/stegdetect wrappers
├── report_generator.py      ← Step 5: produce forensic report
├── visualize.py             ← Step 6: charts and bit-plane views
├── dataset/                 ← Input data (generated)
├── output/                  ← Final findings and reports
└── requirements.txt         ← Dependencies
```

## 🔬 Algorithms Explained

- **Chi-Square Test**: Detects LSB embedding by looking for "equalized" Pairs of Values (PoVs) in pixel distributions.
- **RS Analysis**: Measures the correlation between LSBs and surrounding bits; stego content typically weakens this correlation.
- **Entropy**: Measures the randomness of a file; encrypted or compressed hidden data usually results in higher entropy.
- **Audio FFT**: Analyzes the frequency spectrum of WAV files to identify anomalous noise signatures.

## ⚖️ License
This project is for educational purposes as part of a cybersecurity curriculum.
