# Autonomous Driving Perception System (ADAS Copilot)

A complete AI-based autonomous driving perception prototype that detects road objects,
estimates their real-world distance, tracks them across frames, and raises collision alerts
— all running locally on a CPU or in the cloud using free, open-source models.

---

## Hackathon 2026: Problem & Solution Summary

- **Theme**: AI / Computer Vision / Road Safety
- **The Problem**: Commercial ADAS and collision-avoidance systems rely on expensive LiDAR, radar, and proprietary hardware, leaving everyday vehicles and mixed-traffic roads (cars, pedestrians, motorcycles, and auto-rickshaws) without affordable real-time hazard alerts or post-drive safety analytics. Furthermore, local CLI prototypes are hard for non-technical judges or fleet reviewers to test without setting up Python environments and GPU/model weights.
- **What We Built to Resolve It (Our Solution)**:
  1. **Zero-LiDAR Monocular Perception**: Combines **YOLO11** object detection with **MiDaS_small** monocular depth estimation and pinhole camera geometry fusion to compute metric distances, track objects across frames (IOU + centroid), suppress duplicate rider-on-motorcycle boxes, reclassify rickshaws, and raise per-class **Time-To-Collision (TTC)** warnings.
  2. **Interactive Web MVP (`app.py`)**: Built a 2-tab Streamlit web application deployed online so judges can test immediately:
     - **Instant Demo & Analytics**: Pre-computed 1,650-frame annotated HUD video, traffic/risk charts, near-miss incident timeline (`TTC < 3s`), and downloadable Markdown/JSON/CSV reports with zero wait time.
     - **Live Dashcam Video Analyzer**: Built-in real dashcam demo (`twst vid01.mp4`) or custom video upload, cached model weights, CPU-friendly `Fast Demo` preset, live HUD preview, and H.264 browser-playable output.
- **Cloud Performance Note**: When running live video analysis on the deployed cloud app, processing can take a bit more time than local execution because it runs on shared cloud compute rather than a dedicated local CPU/GPU. For instant exploration, use the **Instant Demo & Analytics** tab.

---

## What It Does

| Feature | Detail |
|---|---|
| **Object Detection** | YOLO11s detects cars, trucks, buses, motorcycles, bicycles, pedestrians, rickshaws, traffic lights, stop signs |
| **Depth Estimation** | MiDaS small generates a per-pixel relative depth map from a single monocular camera |
| **Distance Estimation** | Pinhole camera model (primary) fused with MiDaS depth ranking (secondary) → metric meters |
| **Object Tracking** | IOU + centroid matching assigns persistent IDs, detects approach/recession |
| **Rider Suppression** | Pedestrian-on-motorcycle overlap detection suppresses duplicate labels |
| **Rickshaw Detection** | Aspect-ratio heuristic reclassifies misdetected rickshaws from truck/car |
| **Collision Alerts** | Per-class TTC thresholds trigger WARNING / EMERGENCY banners |
| **Post-Drive Report** | Auto-generates Markdown + JSON report + frame-level CSV + incidents CSV |

---

## Hardware & FPS Benchmark

> Tested on local CPU hardware (Intel Core i7). GPU (`--device cuda`) will be ~4-10x faster.

| Configuration | Hardware | Avg. FPS | Notes |
|:---:|:---:|:---:|:---|
| YOLO11s + MiDaS_small, `--frame-skip 1` | CPU (i7) | ~25 FPS | Full quality, every frame |
| YOLO11s + MiDaS_small, `--detect-interval 4`, `--depth-interval 3` | CPU (i7) | ~120–180 FPS | Default pipeline mode |
| YOLO11n + MiDaS_small, `--frame-skip 1` | CPU (i7) | ~371 FPS | Nano model, frame-skip bypass |
| YOLO11s + MiDaS_small | CUDA GPU | ~3–8× faster | `--device cuda` |

> **Best Presentation Setting:** `--detect-interval 4 --depth-interval 3` balances quality & real-time speed.

---

## Architecture

```
╔══════════════════════════════════════════════════════════════════════╗
║            AUTONOMOUS DRIVING PERCEPTION PIPELINE                   ║
╠══════════════════════════════════════════════════════════════════════╣
║                                                                      ║
║  [Camera / Video File]                                               ║
║         │                                                            ║
║         ▼                                                            ║
║  ┌──────────────────┐    ┌──────────────────────┐                   ║
║  │  detector.py     │    │  depth_estimator.py   │                   ║
║  │  YOLO11s         │    │  MiDaS_small          │                   ║
║  │  → bboxes,       │    │  → H×W depth map      │                   ║
║  │    class, conf   │    │    (relative)          │                   ║
║  └────────┬─────────┘    └──────────┬─────────────┘                 ║
║           │                         │                                ║
║           └──────────┬──────────────┘                                ║
║                      ▼                                               ║
║           ┌──────────────────────┐                                   ║
║           │  fusion.py           │                                   ║
║           │  Geometric dist +    │                                   ║
║           │  MiDaS depth rank    │                                   ║
║           │  → distance_m/object │                                   ║
║           └──────────┬───────────┘                                   ║
║                      ▼                                               ║
║           ┌──────────────────────┐                                   ║
║           │  tracker.py          │                                   ║
║           │  IOU + centroid      │                                   ║
║           │  → track IDs,        │                                   ║
║           │    approach/recede   │                                   ║
║           └──────────┬───────────┘                                   ║
║                      ▼                                               ║
║           ┌──────────────────────┐    ┌──────────────────────────┐  ║
║           │  visualizer.py       │    │  report_generator.py     │  ║
║           │  HUD overlay v5:     │    │  • Frame CSV log         │  ║
║           │  • Minimalist boxes  │    │  • Incidents CSV         │  ║
║           │  • TTC color coding  │    │  • Traffic composition   │  ║
║           │  • BEV threat map    │    │  • Markdown + JSON report│  ║
║           │  • Threat table      │    └──────────────────────────┘  ║
║           └──────────┬───────────┘                                   ║
║                      ▼                                               ║
║         [Annotated Video + Dashboard + Reports]                      ║
║                                                                      ║
╚══════════════════════════════════════════════════════════════════════╝
```

---

## Setup (One-Time)

```bash
# 1. Extract the zip, enter the folder
cd perception_system

# 2. Create a virtual environment
python -m venv venv
venv\Scripts\activate           # Windows
source venv/bin/activate        # Linux/Mac

# 3. Run setup — installs deps, downloads model weights, runs tests
python setup.py
```

> **First run downloads ~96 MB total:**
> - `yolo11s.pt` — YOLO11 Standard weights (~19 MB)
> - MiDaS small weights (~90 MB, cached by torch.hub)

---

## Running

### Easiest: Single-Click Presenter Script
Open `run_test.py`, set your video path on line 14, and click ▶ Run:
```python
INPUT_VIDEO_PATH = r"C:\path\to\your_test_video.mp4"
```

### CLI (Full Control)
```bash
# Webcam live
python main.py --source 0 --show

# Video file, save annotated output + live preview
python main.py --source driving.mp4 --output result.mp4 --show

# Fast mode (every 4th frame detected, every 3rd depth estimated)
python main.py --source driving.mp4 --output result.mp4 --detect-interval 4 --depth-interval 3 --show

# Test on first 100 frames only
python main.py --source driving.mp4 --max-frames 100 --show
```

---

## Output Files (Auto-Generated in `outputs/`)

| File | Contents |
|---|---|
| `annotated_*.mp4` | Full HUD-annotated video |
| `perception_summary_*.md` | Readable Markdown report |
| `perception_summary_*.json` | Structured JSON report |
| `frame_log_*.csv` | Every frame × every object: dist, speed, TTC, risk |
| `incidents_*.csv` | Critical events where TTC dropped below 3.0s |

---

## Project Structure

```
perception_system/
├── run_test.py               ← Presenter-friendly single-click runner
├── main.py                   ← CLI entry point (full control)
├── run_batch.py              ← Batch test multiple videos
├── setup.py                  ← One-shot setup + weight download
├── requirements.txt
├── src/
│   ├── detector.py           ← YOLO wrapper + rickshaw/rider reclassification
│   ├── depth_estimator.py    ← MiDaS wrapper, returns relative depth map
│   ├── fusion.py             ← Merges detection + depth → metric distances
│   ├── tracker.py            ← IOU/centroid multi-object tracker
│   ├── visualizer.py         ← HUD overlay v5 + collision alert logic
│   ├── pipeline.py           ← Orchestrates all modules frame-by-frame
│   └── report_generator.py   ← CSV + JSON + Markdown post-drive report
├── models/                   ← YOLO weights stored here after setup
├── tests/
│   └── test_synthetic.py     ← 6 unit tests (no model weights needed)
└── outputs/                  ← All output files saved here
```

---

## Distance Estimation: How It Works

Real-world distance is estimated using the **pinhole camera model**:

```
distance_m = (real_world_height_m × focal_length_px) / box_height_px
```

Where:
- `real_world_height_m` is a per-class constant (e.g. car = 1.55m, pedestrian = 1.7m, rickshaw = 1.8m)
- `focal_length_px` is derived from `frame_width` and assumed FOV (default 70°, tune with `--fov`)
- `box_height_px` is the bounding box height from YOLO

MiDaS relative depth is used as a secondary signal to adjust the estimate up/down
based on how the object ranks in the scene's depth ordering.

**Tuning for your camera:**
- Webcam / laptop camera → `--fov 65`
- Wide-angle dashcam → `--fov 120`
- Narrow lens → `--fov 50`

---

## Collision Risk Thresholds

| Class | CRITICAL TTC | WARNING Distance |
|---|---|---|
| Pedestrian | TTC ≤ 3s | < 7m |
| Car | TTC ≤ 3s | < 6m |
| Truck / Bus | TTC ≤ 3s | < 8m |
| Motorcycle | TTC ≤ 3s | < 8m |
| Rickshaw | TTC ≤ 3s | < 7m |

---

## Free Datasets for Testing

| Dataset | Format | URL |
|---|---|---|
| KITTI | Stereo + Video | http://www.cvlibs.net/datasets/kitti/ |
| Cityscapes | Video + Semantic | https://www.cityscapes-dataset.com/ |
| BDD100K | Dashcam video | https://bdd-data.berkeley.edu/ |
| nuScenes | Multi-sensor | https://www.nuscenes.org/ |

---

## Future Improvements

- Lane detection (LaneNet or simple Hough-line approach)
- Traffic sign recognition (GTSRB-trained classifier)
- Vehicle speed estimation (optical flow)
- GPU acceleration (`--device cuda`)
- Swap MiDaS for Depth Anything v2 for better metric depth accuracy
- Replace simple tracker with ByteTrack/DeepSORT for crowded scenes
- 3D bounding box estimation

---

## Technologies

**Python · PyTorch · Ultralytics YOLO11 · MiDaS · OpenCV · NumPy · timm · Streamlit**

All free and open-source. No paid APIs. No LiDAR required.

---

## Hackathon 2026: Interactive Web App & Free Live Deployment

### Run the Web App Locally
```bash
streamlit run app.py
```

### Features Added in `app.py`
- **Instant Demo & Analytics**: Explore pre-computed drive telemetry, traffic composition, risk distribution, minimum distance trends, critical near-miss incidents (`TTC < 3s`), and downloadable Markdown/JSON/CSV reports.
- **Live Dashcam Video Analyzer**: Upload a dashcam video (`.mp4`, `.avi`, `.mov`) or test with the built-in `twst vid01.mp4` demo clip, tune presets (`Fast Demo` / `Balanced Quality` / `Custom`), watch live annotated frames & collision alerts, and play/download the annotated output video and safety reports. *(Note: live video processing takes a bit more time on shared cloud compute compared to a local CPU/GPU.)*

### Deploy Live on Render (Recommended)
This repository includes `Dockerfile`, `render.yaml`, and `.streamlit/config.toml` configured for Render:
1. Open the [Render Dashboard](https://dashboard.render.com/), click **New + → Blueprint** (or **Web Service**), and connect `mian-hussnain/project-hackathon-2026`.
2. Render automatically detects `render.yaml` and `Dockerfile` and exposes Streamlit on `$PORT`.

### Free Alternatives (Hugging Face Spaces / Streamlit Community Cloud)
1. Go to [huggingface.co/new-space](https://huggingface.co/new-space), choose **Docker** (Blank) and **Free CPU basic (16 GB RAM)**.
2. Connect/mirror `mian-hussnain/project-hackathon-2026` (or push this repo to the Space's git remote).
3. Hugging Face Spaces builds `Dockerfile` and serves `app.py` on port `7860` automatically.

### Alternative: Deploy Free on Streamlit Community Cloud
1. Go to [share.streamlit.io](https://share.streamlit.io/), click **New app**, and select `mian-hussnain/project-hackathon-2026` (`main` branch, `app.py`).
2. `packages.txt` and `requirements.txt` are pre-configured (note: Streamlit Cloud free tier has ~1 GB RAM, so use `Fast Demo` / `yolo11n.pt` if memory is tight).
