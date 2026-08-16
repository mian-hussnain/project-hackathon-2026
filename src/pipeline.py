"""
pipeline.py
Wires together: video input -> detection -> depth -> fusion -> tracking
-> visualization -> report generation.
"""

import time
import datetime
import cv2

from detector import ObjectDetector
from depth_estimator import DepthEstimator
from fusion import fuse_detections_with_depth
from tracker import CentroidIOUTracker
from visualizer import draw_overlay, generate_warnings, SIDEBAR_WIDTH
from report_generator import PerceptionReportGenerator


class PerceptionPipeline:
    def __init__(self,
                 model_path: str = "yolo11s.pt",
                 depth_model: str = "MiDaS_small",
                 conf_threshold: float = 0.50,
                 device: str = "cpu",
                 horizontal_fov_deg: float = 70.0,
                 run_depth_every_n_frames: int = 3,
                 detect_every_n_frames: int = 4,
                 imgsz: int = 960,
                 output_dir: str = "outputs"):
        self.detector = ObjectDetector(model_path, conf_threshold, device, imgsz=imgsz)
        self.depth_est = DepthEstimator(depth_model, device)
        self.tracker = CentroidIOUTracker()
        self.fov_deg = horizontal_fov_deg

        self.depth_every = run_depth_every_n_frames
        self.detect_every = max(1, detect_every_n_frames)

        self._depth_map = None
        self._last_detections = []
        self._frame_count = 0
        self.report_gen = PerceptionReportGenerator(output_dir=output_dir)

    def process_frame(self, frame, frame_idx: int = 0, total_frames: int = 0):
        t0 = time.time()
        self._frame_count += 1

        # 1. Detection (runs every detect_every frames)
        if self._frame_count % self.detect_every == 1 or self._frame_count == 1:
            self._last_detections = self.detector.detect(frame)

        detections = self._last_detections

        # 2. Depth estimation (runs every depth_every frames)
        if self._depth_map is None or self._frame_count % self.depth_every == 0:
            self._depth_map = self.depth_est.estimate(frame)

        # 3. Fusion & Tracking (runs every frame)
        fused = fuse_detections_with_depth(
            detections, self._depth_map, frame.shape[1], self.fov_deg, frame_height_px=frame.shape[0]
        )
        fused = self.tracker.update(fused, frame_w=frame.shape[1], frame_h=frame.shape[0])
        warnings = generate_warnings(fused, self.tracker)

        # Log frame for summary report & live event log
        ts_str = datetime.datetime.now().strftime("%H:%M:%S")
        self.report_gen.log_frame(frame_idx, ts_str, fused)

        fps = 1.0 / max(time.time() - t0, 1e-6)
        annotated = draw_overlay(
            frame.copy(), fused, self.tracker,
            fps=fps, frame_idx=frame_idx, total_frames=total_frames,
            event_log=self.report_gen.events
        )
        return annotated, fused, warnings

    def run(self, source=0, output_path=None, show=False, max_frames=None, frame_skip: int = 1):
        cap = cv2.VideoCapture(source)
        if not cap.isOpened():
            raise RuntimeError(f"Cannot open video source: {source}")

        fps_in = cap.get(cv2.CAP_PROP_FPS) or 25.0
        width = int(cap.get(cv2.CAP_PROP_FRAME_WIDTH))
        height = int(cap.get(cv2.CAP_PROP_FRAME_HEIGHT))
        total_frames = int(cap.get(cv2.CAP_PROP_FRAME_COUNT))
        if max_frames:
            total_frames = min(total_frames, max_frames)

        writer = None
        if output_path:
            fourcc = cv2.VideoWriter_fourcc(*"mp4v")
            writer = cv2.VideoWriter(output_path, fourcc, fps_in, (width + SIDEBAR_WIDTH, height))

        frame_skip = max(1, int(frame_skip))
        frame_idx = 0
        last_annotated = None
        t_start = time.time()

        try:
            while True:
                ret, frame = cap.read()
                if not ret:
                    break

                should_process = (frame_idx % frame_skip == 0) or (last_annotated is None)

                if should_process:
                    annotated, fused, warnings = self.process_frame(
                        frame, frame_idx=frame_idx, total_frames=total_frames
                    )
                    last_annotated = annotated
                    if warnings:
                        print(f"Frame {frame_idx}: " + " | ".join(warnings), flush=True)
                else:
                    annotated = last_annotated

                if writer:
                    writer.write(annotated)
                if show:
                    cv2.imshow("Autonomous Driving Perception", annotated)
                    if cv2.waitKey(1) & 0xFF == ord("q"):
                        break

                frame_idx += 1
                if max_frames and frame_idx >= max_frames:
                    break

        finally:
            cap.release()
            if writer:
                writer.release()
            if show:
                cv2.destroyAllWindows()

        t_elapsed = time.time() - t_start
        avg_fps = frame_idx / max(t_elapsed, 1e-6)

        # Generate final summary report
        video_name = str(source)
        report_files = self.report_gen.generate_report(video_name, t_elapsed, avg_fps)
        print("\n" + "="*60)
        print("PERCEPTION PIPELINE EXECUTION COMPLETE!")
        print("="*60)
        print(f"Processed {frame_idx} frames in {t_elapsed:.2f}s ({avg_fps:.2f} FPS).")
        print(f"Summary Report (Markdown): {report_files['markdown']}")
        print(f"Summary Report (JSON):     {report_files['json']}")
        print(f"Frame Log CSV:             {report_files.get('frame_csv', 'N/A')}")
        print(f"Incidents CSV:             {report_files.get('incidents_csv', 'N/A')}")
        if output_path:
            print(f"Annotated Video Output:    {output_path}")

        return frame_idx
