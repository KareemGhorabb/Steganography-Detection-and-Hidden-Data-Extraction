import os
import json
import numpy as np
from PIL import Image
import wave

# Configuration
OUTPUT_DIR = "output/extracted"
MANIFEST_PATH = "dataset/manifest.json"

def extract_lsb_image(image_path):
    """Extracts secret data from the LSB of an image."""
    img = Image.open(image_path).convert('RGB')
    pixels = np.array(img).flatten()
    
    # 1. Extract the 32-bit length prefix
    length_bits = "".join([str(pixels[i] & 1) for i in range(32)])
    length = int(length_bits, 2)
    
    # 2. Extract the actual data
    if length > len(pixels) - 32:
        return None
        
    data_bits = "".join([str(pixels[i] & 1) for i in range(32, 32 + length)])
    
    # Convert bits to characters
    secret_data = ""
    for i in range(0, len(data_bits), 8):
        byte = data_bits[i:i+8]
        secret_data += chr(int(byte, 2))
        
    return secret_data

def extract_lsb_audio(audio_path):
    """Extracts secret data from the LSB of a WAV file."""
    with wave.open(audio_path, 'r') as wf:
        n_frames = wf.getnframes()
        data = wf.readframes(n_frames)
        data = np.frombuffer(data, dtype=np.int16)
        
    # 1. Extract the 32-bit length prefix
    length_bits = "".join([str(data[i] & 1) for i in range(32)])
    length = int(length_bits, 2)
    
    # 2. Extract the actual data
    if length > len(data) - 32:
        return None
        
    data_bits = "".join([str(data[i] & 1) for i in range(32, 32 + length)])
    
    secret_data = ""
    for i in range(0, len(data_bits), 8):
        byte = data_bits[i:i+8]
        secret_data += chr(int(byte, 2))
        
    return secret_data

def main():
    print("Running extraction module...")
    
    if not os.path.exists(OUTPUT_DIR):
        os.makedirs(OUTPUT_DIR)
        
    manifest = {}
    if os.path.exists(MANIFEST_PATH):
        with open(MANIFEST_PATH, "r") as f:
            manifest_list = json.load(f)
            manifest = {item["filename"]: item for item in manifest_list}
            
    # Load detection report to know which files to target
    detection_report_path = "output/detection_report.json"
    if not os.path.exists(detection_report_path):
        print("Detection report not found. Run detect.py first.")
        return
        
    with open(detection_report_path, "r") as f:
        detection_results = json.load(f)
        
    extraction_log = []
    
    for res in detection_results:
        if res["stego_detected"]:
            fname = res["filename"]
            # Look for the file in dataset/stego (usually flagged ones are there)
            fpath = os.path.join("dataset/stego", fname)
            if not os.path.exists(fpath):
                # Try clean dir just in case of false positives
                fpath = os.path.join("dataset/clean", fname)
                
            if not os.path.exists(fpath):
                continue
                
            print(f"Attempting extraction from {fname}...")
            ext = os.path.splitext(fname)[1].lower()
            payload = None
            
            if ext in [".png", ".bmp"]:
                payload = extract_lsb_image(fpath)
            elif ext == ".wav":
                payload = extract_lsb_audio(fpath)
                
            if payload:
                # Save extracted payload
                out_name = f"extracted_{fname}.txt"
                out_path = os.path.join(OUTPUT_DIR, out_name)
                with open(out_path, "w") as f:
                    f.write(payload)
                
                # Validation
                is_valid = False
                original_payload = manifest.get(fname, {}).get("payload")
                if original_payload == payload:
                    is_valid = True
                
                extraction_log.append({
                    "filename": fname,
                    "extracted_payload": payload,
                    "is_valid": is_valid,
                    "original_payload": original_payload
                })
                print(f"Extraction successful: {payload[:30]}...")
            else:
                print(f"Extraction failed for {fname}")
                
    with open("output/extraction_report.json", "w") as f:
        json.dump(extraction_log, f, indent=4)
        
    print(f"Extraction complete. Results saved to output/extraction_report.json")

if __name__ == "__main__":
    main()
