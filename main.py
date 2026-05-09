import subprocess
import sys
import os

def run_script(script_name):
    print(f"\n{'='*60}")
    print(f" EXECUTING: {script_name}")
    print(f"{'='*60}")
    try:
        # Use sys.executable to ensure we use the same python interpreter
        result = subprocess.run([sys.executable, script_name], check=True)
        return True
    except subprocess.CalledProcessError as e:
        print(f"Error running {script_name}: {e}")
        return False

def main():
    print("Welcome to the Steganography Detection & Hidden Data Extraction Lab")
    print("Project Root:", os.getcwd())
    
    # 1. Dataset Preparation
    if not run_script("prepare_dataset.py"):
        print("Dataset preparation failed. Aborting.")
        return

    # 2. Tool Availability Check (Optional step)
    run_script("tool_wrappers.py")

    # 3. Detection
    if not run_script("detect.py"):
        print("Detection failed. Aborting.")
        return

    # 4. Extraction
    if not run_script("extract.py"):
        print("Extraction failed. Aborting.")
        return

    # 5. Visualization
    if not run_script("visualize.py"):
        print("Visualization failed. Skipping.")

    # 6. Forensic Report Generation
    if not run_script("report_generator.py"):
        print("Report generation failed.")
        return

    print("\n" + "#"*60)
    print(" LAB PIPELINE COMPLETE ")
    print("#"*60)
    print("Results summary:")
    print(" - Dataset: dataset/")
    print(" - Extracted Data: output/extracted/")
    print(" - Detection Report: output/detection_report.json")
    print(" - Visualizations: output/visualizations/")
    print(" - FINAL FORENSIC REPORT: output/forensic_report.md")
    print("#"*60)

if __name__ == "__main__":
    main()
