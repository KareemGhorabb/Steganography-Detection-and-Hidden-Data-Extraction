import os
import json
import numpy as np
import matplotlib.pyplot as plt
from PIL import Image

# Configuration
VIS_DIR = "output/visualizations"

def plot_lsb_layer(image_path, output_path):
    """Visualizes the LSB layer of an image."""
    img = Image.open(image_path).convert('RGB')
    pixels = np.array(img)
    
    # Extract LSB of the Red channel (usually enough to see patterns)
    lsb_layer = (pixels[:, :, 0] & 1) * 255
    
    plt.figure(figsize=(8, 8))
    plt.imshow(lsb_layer, cmap='gray')
    plt.title(f"LSB Layer Visualization: {os.path.basename(image_path)}")
    plt.axis('off')
    plt.savefig(output_path)
    plt.close()

def plot_histogram_comparison(clean_path, stego_path, output_path):
    """Plots a comparison of pixel histograms."""
    clean_img = Image.open(clean_path).convert('L')
    stego_img = Image.open(stego_path).convert('L')
    
    clean_pixels = np.array(clean_img).flatten()
    stego_pixels = np.array(stego_img).flatten()
    
    plt.figure(figsize=(10, 5))
    plt.subplot(1, 2, 1)
    plt.hist(clean_pixels, bins=256, color='blue', alpha=0.7)
    plt.title("Clean Image Histogram")
    
    plt.subplot(1, 2, 2)
    plt.hist(stego_pixels, bins=256, color='red', alpha=0.7)
    plt.title("Stego Image Histogram")
    
    plt.tight_layout()
    plt.savefig(output_path)
    plt.close()

def plot_detection_metrics(report_path, output_path):
    """Plots detection confidence per file."""
    if not os.path.exists(report_path):
        return
        
    with open(report_path, "r") as f:
        data = json.load(f)
        
    filenames = [item["filename"] for item in data]
    scores = [item["confidence_score"] for item in data]
    
    plt.figure(figsize=(12, 6))
    colors = ['red' if score > 0.5 else 'blue' for score in scores]
    plt.bar(filenames, scores, color=colors)
    plt.xticks(rotation=45, ha='right')
    plt.ylabel("Detection Confidence Score")
    plt.title("Steganography Detection Confidence per File")
    plt.ylim(0, 1.1)
    plt.tight_layout()
    plt.savefig(output_path)
    plt.close()

def main():
    print("Generating visualizations...")
    if not os.path.exists(VIS_DIR):
        os.makedirs(VIS_DIR)
        
    # 1. Plot LSB for some files
    stego_files = [f for f in os.listdir("dataset/stego") if f.endswith(".png")]
    if stego_files:
        sample_stego = stego_files[0]
        plot_lsb_layer(os.path.join("dataset/stego", sample_stego), 
                       os.path.join(VIS_DIR, f"lsb_{sample_stego}.png"))
        
    # 2. Plot Histogram Comparison
    clean_files = [f for f in os.listdir("dataset/clean") if f.endswith(".png")]
    if clean_files and stego_files:
        plot_histogram_comparison(os.path.join("dataset/clean", clean_files[0]),
                                  os.path.join("dataset/stego", stego_files[0]),
                                  os.path.join(VIS_DIR, "histogram_comparison.png"))
                                  
    # 3. Plot Detection Metrics
    plot_detection_metrics("output/detection_report.json", 
                          os.path.join(VIS_DIR, "detection_metrics.png"))
    
    print(f"Visualizations saved to {VIS_DIR}")

if __name__ == "__main__":
    main()
