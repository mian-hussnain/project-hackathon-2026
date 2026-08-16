"""
main.py
CLI entry point.

Examples:
  python main.py --source 0                      # webcam, live window
  python main.py --source driving.mp4 --output out.mp4
  python main.py --source driving.mp4 --output out.mp4 --no-show
"""

import argparse
import sys
import os

sys.path.insert(0, os.path.join(os.path.dirname(__file__), "src"))

from pipeline import PerceptionPipeline  # noqa: E402


def parse_args():
    p = argparse.ArgumentParser(description="Autonomous Driving Perception System")
    p.add_argument("--source", default="0",
                    help="Webcam index (e.g. 0) or path to a video file")
    p.add_argument("--output", default=None, help="Path to save annotated output video")
    p.add_argument("--model", default="yolo11s.pt", help="YOLO model weights path")
    p.add_argument("--imgsz", type=int, default=960, help="YOLO input image size (default 960)")
    p.add_argument("--depth-model", default="MiDaS_small",
                    choices=["MiDaS_small", "DPT_Hybrid", "DPT_Large"])
    p.add_argument("--conf", type=float, default=0.50,
                   help="Detection confidence threshold (default 0.50 — rejects ambiguous detections)")
    p.add_argument("--device", default="cpu", choices=["cpu", "cuda"])
    p.add_argument("--fov", type=float, default=70.0, help="Assumed horizontal camera FOV (deg)")
    p.add_argument("--show", action="store_true", help="Show a live preview window")
    p.add_argument("--max-frames", type=int, default=None, help="Stop after N frames (for testing)")
    p.add_argument("--frame-skip", type=int, default=1,
                   help="Process 1 in every N frames (e.g. 3 = ~3x faster, slight temporal smoothing)")
    p.add_argument("--depth-interval", type=int, default=3,
                   help="Run depth model every N frames (default 3 for speed)")
    p.add_argument("--detect-interval", type=int, default=4,
                   help="Run YOLO every N frames; tracker runs every frame (default 4)")
    return p.parse_args()


def main():
    args = parse_args()
    source = int(args.source) if args.source.isdigit() else args.source

    pipeline = PerceptionPipeline(
        model_path=args.model,
        depth_model=args.depth_model,
        conf_threshold=args.conf,
        device=args.device,
        horizontal_fov_deg=args.fov,
        run_depth_every_n_frames=args.depth_interval,
        detect_every_n_frames=args.detect_interval,
        imgsz=args.imgsz,
    )

    n = pipeline.run(source=source, output_path=args.output, show=args.show,
                      max_frames=args.max_frames, frame_skip=args.frame_skip)
    print(f"Processed {n} frames.")
    if args.output:
        print(f"Saved annotated video to: {args.output}")


if __name__ == "__main__":
    main()
