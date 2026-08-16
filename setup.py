"""
setup.py
Run this ONCE after cloning/extracting the project:

    python setup.py

It will:
  1. Install all Python dependencies from requirements.txt
  2. Pre-download the YOLO11n weights (~6 MB) into models/
  3. Pre-download the MiDaS small weights (~90 MB) into models/
  4. Run the 6 synthetic unit tests to confirm everything works
  5. Print the commands you can use to run the system
"""

import subprocess
import sys
import os

def run(cmd, desc=""):
    print(f"\n>>> {desc or cmd}")
    result = subprocess.run(cmd, shell=True)
    if result.returncode != 0:
        print(f"[ERROR] Step failed: {desc}")
        sys.exit(1)

def main():
    print("=" * 60)
    print("  Autonomous Driving Perception System — Setup")
    print("=" * 60)

    # 1. Install deps
    run(f'"{sys.executable}" -m pip install -r requirements.txt',
        "Installing Python dependencies...")

    # 2. Download YOLO weights
    print("\n>>> Downloading YOLO11n weights (~6 MB)...")
    from ultralytics import YOLO
    model = YOLO("yolo11n.pt")                   # auto-downloads to cwd
    os.makedirs("models", exist_ok=True)
    import shutil
    if os.path.exists("yolo11n.pt"):
        shutil.move("yolo11n.pt", "models/yolo11n.pt")
    print("    Saved to models/yolo11n.pt")

    # 3. Download MiDaS weights
    print("\n>>> Downloading MiDaS_small weights (~90 MB)...")
    import torch
    midas = torch.hub.load("intel-isl/MiDaS", "MiDaS_small")
    print("    MiDaS_small ready.")

    # 4. Run unit tests
    run(f'"{sys.executable}" tests/test_synthetic.py',
        "Running synthetic unit tests...")

    # 5. Done
    print("\n" + "=" * 60)
    print("  Setup complete! Try one of these:")
    print("=" * 60)
    print()
    print("  # Webcam (live window):")
    print("  python main.py --source 0 --show")
    print()
    print("  # Video file, save output:")
    print("  python main.py --source driving.mp4 --output result.mp4 --show")
    print()
    print("  # Lower confidence threshold (detect more objects):")
    print("  python main.py --source driving.mp4 --conf 0.3 --output result.mp4")
    print()
    print("  # Use DPT_Hybrid for better depth accuracy (slower):")
    print("  python main.py --source driving.mp4 --depth-model DPT_Hybrid --output result.mp4")
    print()
    print("  # Quick 30-frame test run:")
    print("  python main.py --source driving.mp4 --max-frames 30 --show")
    print()

if __name__ == "__main__":
    main()
