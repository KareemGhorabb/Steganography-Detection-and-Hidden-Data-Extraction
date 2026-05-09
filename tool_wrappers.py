import subprocess
import shutil
import os

def check_tool(tool_name):
    """Checks if a tool is available in the system path."""
    return shutil.which(tool_name) is not None

def run_steghide_extract(file_path, passphrase=""):
    """
    Wraps steghide extract command.
    steghide extract -sf <file> -p <passphrase>
    """
    if not check_tool("steghide"):
        print("[!] steghide not found. Skipping...")
        return None
        
    try:
        # We try to extract without a password first
        cmd = ["steghide", "extract", "-sf", file_path, "-p", passphrase, "-f"]
        result = subprocess.run(cmd, capture_output=True, text=True, timeout=10)
        return result.stdout
    except Exception as e:
        print(f"[-] Error running steghide: {e}")
        return None

def run_stegdetect(dir_path):
    """
    Wraps stegdetect to scan a directory.
    stegdetect -tjopi <dir>
    """
    if not check_tool("stegdetect"):
        print("[!] stegdetect not found. Skipping...")
        return "stegdetect not available on this system."
        
    try:
        cmd = ["stegdetect", "-tjopi", dir_path]
        result = subprocess.run(cmd, capture_output=True, text=True, timeout=30)
        return result.stdout
    except Exception as e:
        print(f"[-] Error running stegdetect: {e}")
        return None

def main():
    print("Checking external tool availability...")
    tools = ["steghide", "stegdetect"]
    for t in tools:
        status = "Available" if check_tool(t) else "NOT FOUND"
        print(f" - {t}: {status}")
        
    print("\nNote: These tools are optional. The custom Python scripts handle the core LSB tasks.")

if __name__ == "__main__":
    main()
