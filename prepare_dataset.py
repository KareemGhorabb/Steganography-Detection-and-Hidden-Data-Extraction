import os
import json
import random
import numpy as np
from PIL import Image
import wave
import struct

# Configuration
CLEAN_DIR = "dataset/clean"
STEGO_DIR = "dataset/stego"
MANIFEST_PATH = "dataset/manifest.json"

def create_synthetic_image(path, size=(128, 128), color=None):
    """Creates a synthetic RGB image with a smooth gradient."""
    if color is None:
        # Create a smooth gradient
        data = np.zeros((size[1], size[0], 3), dtype=np.uint8)
        for y in range(size[1]):
            for x in range(size[0]):
                data[y, x] = [
                    (x * 255 // size[0]) % 256,
                    (y * 255 // size[1]) % 256,
                    ((x + y) * 255 // (size[0] + size[1])) % 256
                ]
    else:
        data = np.full((size[1], size[0], 3), color, dtype=np.uint8)
    
    img = Image.fromarray(data)
    img.save(path)
    return path

def embed_lsb_image(input_path, output_path, secret_data):
    """
    Simple LSB embedding for RGB images.
    Encodes secret_data into the least significant bit of pixel values.
    """
    img = Image.open(input_path).convert('RGB')
    pixels = np.array(img)
    
    # Convert secret data to bits
    # We'll use a 32-bit length prefix to know how much to extract later
    binary_secret = ''.join([format(ord(c), '08b') for c in secret_data])
    length_prefix = format(len(binary_secret), '032b')
    bit_stream = length_prefix + binary_secret
    
    if len(bit_stream) > pixels.size:
        raise ValueError("Secret data too large for this image.")
    
    # Flatten pixels and modify LSB
    flat_pixels = pixels.flatten()
    for i, bit in enumerate(bit_stream):
        # Clear the LSB and set it to the secret bit
        flat_pixels[i] = (int(flat_pixels[i]) & 0xFE) | int(bit)
        
    new_pixels = flat_pixels.reshape(pixels.shape)
    new_img = Image.fromarray(new_pixels.astype(np.uint8))
    new_img.save(output_path)
    return output_path

def create_synthetic_audio(path, duration=2.0, freq=440, sample_rate=44100):
    """Creates a simple sine wave WAV file using the wave module."""
    t = np.linspace(0, duration, int(sample_rate * duration), False)
    # Generate a sine wave
    audio = np.sin(freq * t * 2 * np.pi)
    # Convert to 16-bit PCM
    audio_int16 = (audio * 32767).astype(np.int16)
    
    with wave.open(path, 'w') as wf:
        wf.setnchannels(1)
        wf.setsampwidth(2)
        wf.setframerate(sample_rate)
        wf.writeframes(audio_int16.tobytes())
    return path

def embed_lsb_audio(input_path, output_path, secret_data):
    """
    LSB embedding for 16-bit PCM audio.
    """
    with wave.open(input_path, 'r') as wf:
        sample_rate = wf.getframerate()
        n_frames = wf.getnframes()
        data = wf.readframes(n_frames)
        data = np.frombuffer(data, dtype=np.int16).copy()
    
    binary_secret = ''.join([format(ord(c), '08b') for c in secret_data])
    length_prefix = format(len(binary_secret), '032b')
    bit_stream = length_prefix + binary_secret
    
    if len(bit_stream) > len(data):
        raise ValueError("Secret data too large for this audio file.")
    
    # Modify LSB of audio samples
    for i, bit in enumerate(bit_stream):
        data[i] = (data[i] >> 1 << 1) | int(bit)
        
    with wave.open(output_path, 'w') as wf:
        wf.setnchannels(1)
        wf.setsampwidth(2)
        wf.setframerate(sample_rate)
        wf.writeframes(data.tobytes())
    return output_path

def main():
    print("Generating dataset...")
    manifest = []
    
    secrets = [
        "CONFIDENTIAL: Project Manhattan coordinates 40.7128N 74.0060W. Immediate extraction required. Do not fail. Backup at 40.7484N 73.9857W.",
        "URGENT: Agent Orange compromised. Vault password is 'Hunter2-Secure-Long-Password-2026'. Abort mission now. Secondary contact via signal.",
        "INTEL: Data exfiltration from target server successful. Payload 0xDEADBEEF confirmed. Clearing logs in 5 mins. Meet at safehouse Gamma.",
        "SIGNAL: The owl flies at midnight. Repeat, the owl flies at midnight. Confirm reception via channel 7. Authentication code: RED-WOLF-99."
    ]
    
    # 1. Generate Clean Images
    for i in range(3):
        fname = f"clean_img_{i}.png"
        path = os.path.join(CLEAN_DIR, fname)
        create_synthetic_image(path)
        manifest.append({"filename": fname, "type": "image", "is_stego": False, "payload": None})
        
    # 2. Generate Stego Images
    for i in range(3):
        clean_fname = f"cover_img_{i}.png"
        clean_path = os.path.join(CLEAN_DIR, clean_fname) # We use these as covers too
        create_synthetic_image(clean_path)
        
        stego_fname = f"stego_img_{i}.png"
        stego_path = os.path.join(STEGO_DIR, stego_fname)
        payload = secrets[i % len(secrets)]
        embed_lsb_image(clean_path, stego_path, payload)
        manifest.append({"filename": stego_fname, "type": "image", "is_stego": True, "payload": payload})

    # 3. Generate Clean Audio
    for i in range(2):
        fname = f"clean_audio_{i}.wav"
        path = os.path.join(CLEAN_DIR, fname)
        create_synthetic_audio(path)
        manifest.append({"filename": fname, "type": "audio", "is_stego": False, "payload": None})

    # 4. Generate Stego Audio
    for i in range(2):
        clean_fname = f"cover_audio_{i}.wav"
        clean_path = os.path.join(CLEAN_DIR, clean_fname)
        create_synthetic_audio(clean_path)
        
        stego_fname = f"stego_audio_{i}.wav"
        stego_path = os.path.join(STEGO_DIR, stego_fname)
        payload = secrets[(i + 2) % len(secrets)]
        embed_lsb_audio(clean_path, stego_path, payload)
        manifest.append({"filename": stego_fname, "type": "audio", "is_stego": True, "payload": payload})

    with open(MANIFEST_PATH, "w") as f:
        json.dump(manifest, f, indent=4)
        
    print(f"Dataset generated. Manifest saved to {MANIFEST_PATH}")

if __name__ == "__main__":
    main()
