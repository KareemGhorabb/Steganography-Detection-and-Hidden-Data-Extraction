import sys
import os
from detect import run_detection

def main():
    if len(sys.argv) < 2:
        print("Usage: python test_custom.py <path_to_file>")
        return
        
    file_path = sys.argv[1]
    
    if not os.path.exists(file_path):
        print(f"Error: File '{file_path}' not found.")
        return
        
    print(f"\n{'='*60}")
    print(f" ANALYZING CUSTOM FILE: {os.path.basename(file_path)}")
    print(f"{'='*60}")
    
    try:
        report = run_detection(file_path)
        
        print(f"Stego Detected: {report['stego_detected']}")
        print(f"Confidence Score: {report['confidence_score']:.2f}")
        print("\nMethod Details:")
        for method in report['methods']:
            print(f" - {method['method'].replace('_', ' ').title()}:")
            for key, val in method.items():
                if key != 'method':
                    print(f"   * {key}: {val}")
                    
        if report['stego_detected']:
            print("\n[!] WARNING: Potential hidden data detected.")
            print("Try running 'python extract.py' (after placing file in dataset/stego) to attempt recovery.")
        else:
            print("\n[+] Analysis complete: No strong indicators of LSB steganography found.")
            
    except Exception as e:
        print(f"Error during analysis: {e}")

if __name__ == "__main__":
    main()
