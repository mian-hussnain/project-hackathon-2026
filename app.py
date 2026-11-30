"""
app.py
Streamlit Interactive Web App for the Autonomous Driving Perception System.

Preserves all existing CLI/pipeline functionality while providing a live,
judge-ready web MVP with:
  1. Instant Demo & Analytics Explorer (pre-computed drive telemetry & reports)
  2. Live Dashcam Video Analyzer (upload video, run PerceptionPipeline, view HUD & reports)
  3. Instant Road-Scene Image Inspector (single-frame detection, depth, distance & risk HUD)
"""

import glob
import hashlib
import json
import os
import shutil
import subprocess
import sys
import tempfile
import time

import cv2
import numpy as np
import pandas as pd
import streamlit as st

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
SRC_DIR = os.path.join(BASE_DIR, "src")
if SRC_DIR not in sys.path:
    sys.path.insert(0, SRC_DIR)

from pipeline import PerceptionPipeline  # noqa: E402
from report_generator import PerceptionReportGenerator  # noqa: E402
from tracker import CentroidIOUTracker  # noqa: E402
from visualizer import SIDEBAR_WIDTH  # noqa: E402

st.set_page_config(
    page_title="ADAS Perception Copilot — Hackathon 2026",
    page_icon="🚘",
    layout="wide",
    initial_sidebar_state="expanded",
)


@st.cache_resource
def load_pipeline(
    model_path: str,
    depth_model: str,
    conf_threshold: float,
    fov_deg: float,
    detect_interval: int,
    depth_interval: int,
    imgsz: int,
    output_dir: str,
) -> PerceptionPipeline:
    """Cache heavy YOLO + MiDaS model weights across Streamlit reruns."""
    return PerceptionPipeline(
        model_path=model_path,
        depth_model=depth_model,
        conf_threshold=conf_threshold,
        device="cpu",
        horizontal_fov_deg=fov_deg,
        run_depth_every_n_frames=depth_interval,
        detect_every_n_frames=detect_interval,
        imgsz=imgsz,
        output_dir=output_dir,
    )


def create_video_writer(output_path: str, fps: float, width: int, height: int):
    """Try H.264 (browser-friendly) first, falling back to mp4v."""
    for codec in ("avc1", "H264", "mp4v"):
        fourcc = cv2.VideoWriter_fourcc(*codec)
        writer = cv2.VideoWriter(output_path, fourcc, fps, (width, height))
        if writer.isOpened():
            return writer
    raise RuntimeError("Could not initialize OpenCV VideoWriter for output video.")


@st.cache_data(show_spinner="Preparing browser-playable video...")
def ensure_browser_playable_mp4(video_path: str, mtime: float = 0.0) -> str:
    """Transcode OpenCV mp4v/AVI videos to H.264 (yuv420p) via ffmpeg for HTML5 playback."""
    if not video_path or not os.path.exists(video_path):
        return video_path

    ffmpeg_bin = shutil.which("ffmpeg")
    if not ffmpeg_bin:
        return video_path

    key = hashlib.md5(f"{video_path}:{mtime}".encode("utf-8")).hexdigest()[:12]
    out_path = os.path.join(tempfile.gettempdir(), f"adas_h264_{key}.mp4")
    if os.path.exists(out_path) and os.path.getsize(out_path) > 0:
        return out_path

    cmd = [
        ffmpeg_bin,
        "-y",
        "-i", video_path,
        "-c:v", "libx264",
        "-pix_fmt", "yuv420p",
        "-preset", "veryfast",
        "-movflags", "+faststart",
        "-an",
        out_path,
    ]
    try:
        res = subprocess.run(cmd, stdout=subprocess.PIPE, stderr=subprocess.PIPE, timeout=180)
        if res.returncode == 0 and os.path.exists(out_path) and os.path.getsize(out_path) > 0:
            return out_path
    except Exception:
        pass
    return video_path


def read_json_safe(path: str) -> dict:
    """Read JSON with UTF-8 first, falling back to cp1252 for Windows-generated reports."""
    for enc in ("utf-8", "cp1252", "latin-1"):
        try:
            with open(path, "r", encoding=enc) as f:
                return json.load(f)
        except UnicodeDecodeError:
            continue
    with open(path, "r", encoding="utf-8", errors="replace") as f:
        return json.load(f)


def read_csv_safe(path: str | None) -> pd.DataFrame | None:
    """Read CSV safely across UTF-8 and Windows cp1252 encodings."""
    if not path or not os.path.exists(path):
        return None
    for enc in ("utf-8", "cp1252", "latin-1"):
        try:
            return pd.read_csv(path, encoding=enc)
        except UnicodeDecodeError:
            continue
    return pd.read_csv(path, encoding="utf-8", encoding_errors="replace")


def find_demo_artifacts():
    """Locate pre-computed demo outputs in outputs/ for instant exploration."""
    outputs_dir = os.path.join(BASE_DIR, "outputs")
    if not os.path.isdir(outputs_dir):
        return {}

    json_files = sorted(glob.glob(os.path.join(outputs_dir, "perception_summary_*.json")))
    md_files = sorted(glob.glob(os.path.join(outputs_dir, "perception_summary_*.md")))
    frame_csvs = sorted(glob.glob(os.path.join(outputs_dir, "frame_log_*.csv")))
    incident_csvs = sorted(glob.glob(os.path.join(outputs_dir, "incidents_*.csv")))
    videos = sorted(glob.glob(os.path.join(outputs_dir, "*.mp4")))

    return {
        "json": json_files[0] if json_files else None,
        "md": md_files[0] if md_files else None,
        "frame_csv": frame_csvs[0] if frame_csvs else None,
        "incident_csv": incident_csvs[0] if incident_csvs else None,
        "video": videos[0] if videos else None,
    }


def find_local_sample_videos():
    """Find any sample .mp4 files in the repository root."""
    return sorted(
        f for f in glob.glob(os.path.join(BASE_DIR, "*.mp4"))
        if os.path.isfile(f)
    )


def render_analytics_dashboard(summary_data: dict, frame_df: pd.DataFrame | None, incident_df: pd.DataFrame | None):
    """Render KPI metrics, traffic/risk charts, and incident tables."""
    perf = summary_data.get("performance", {})
    metrics = summary_data.get("summary_metrics", {})

    c1, c2, c3, c4 = st.columns(4)
    c1.metric("Frames Processed", perf.get("total_frames_processed", 0))
    c2.metric("Unique Tracked Objects", metrics.get("total_unique_tracks", 0))
    c3.metric("Critical Events", metrics.get("total_critical_events", 0))
    c4.metric("Near-Miss Incidents (TTC < 3s)", metrics.get("total_incidents_ttc_under_3s", 0))

    col_left, col_right = st.columns(2)

    with col_left:
        st.subheader("Traffic Composition")
        traffic = metrics.get("traffic_composition", {})
        if traffic:
            traffic_df = pd.DataFrame(
                [{"Class": k.title(), "Detections": v.get("count", 0), "Share (%)": v.get("pct", 0)}
                 for k, v in traffic.items()]
            ).set_index("Class")
            st.bar_chart(traffic_df["Detections"])
        else:
            st.info("No traffic composition data available.")

    with col_right:
        st.subheader("Risk Level Distribution (%)")
        risk_dist = metrics.get("risk_distribution_pct", {})
        if risk_dist:
            risk_df = pd.DataFrame(
                [{"Risk Level": k.upper(), "Percentage": v} for k, v in risk_dist.items()]
            ).set_index("Risk Level")
            st.bar_chart(risk_df["Percentage"])
        else:
            st.info("No risk distribution data available.")

    if frame_df is not None and not frame_df.empty:
        st.subheader("Minimum Object Distance Over Time (m)")
        dist_series = frame_df.groupby("frame_idx")["distance_m"].min()
        st.line_chart(dist_series)

    if incident_df is not None and not incident_df.empty:
        st.subheader("Critical Near-Miss Incidents (TTC < 3.0s)")
        st.dataframe(incident_df, use_container_width=True)

    tracked = summary_data.get("tracked_objects", [])
    if tracked:
        with st.expander("Tracked Objects Breakdown", expanded=False):
            st.dataframe(pd.DataFrame(tracked), use_container_width=True)


def run_video_analysis(
    video_path: str,
    model_path: str,
    depth_model: str,
    conf: float,
    fov: float,
    detect_interval: int,
    depth_interval: int,
    imgsz: int,
    max_frames: int,
    frame_skip: int,
):
    """Execute PerceptionPipeline on a video with live Streamlit progress & preview."""
    run_out_dir = tempfile.mkdtemp(prefix="adas_run_")
    output_video_path = os.path.join(run_out_dir, "annotated_output.mp4")

    pipeline = load_pipeline(
        model_path=model_path,
        depth_model=depth_model,
        conf_threshold=conf,
        fov_deg=fov,
        detect_interval=detect_interval,
        depth_interval=depth_interval,
        imgsz=imgsz,
        output_dir=run_out_dir,
    )
    # Reset per-run stateful components while keeping cached YOLO + MiDaS weights
    pipeline.tracker = CentroidIOUTracker()
    pipeline.report_gen = PerceptionReportGenerator(output_dir=run_out_dir)
    pipeline._depth_map = None
    pipeline._last_detections = []
    pipeline._frame_count = 0

    cap = cv2.VideoCapture(video_path)
    if not cap.isOpened():
        st.error(f"Could not open video: {video_path}")
        return

    fps_in = cap.get(cv2.CAP_PROP_FPS) or 25.0
    width = int(cap.get(cv2.CAP_PROP_FRAME_WIDTH))
    height = int(cap.get(cv2.CAP_PROP_FRAME_HEIGHT))
    raw_total = int(cap.get(cv2.CAP_PROP_FRAME_COUNT)) or max_frames
    total_frames = min(raw_total, max_frames) if max_frames > 0 else raw_total

    writer = create_video_writer(output_video_path, fps_in, width + SIDEBAR_WIDTH, height)

    progress_bar = st.progress(0, text="Initializing perception pipeline...")
    status_col, alert_col = st.columns([2, 1])
    frame_placeholder = status_col.empty()
    alert_placeholder = alert_col.empty()

    recent_alerts = []
    frame_idx = 0
    last_annotated = None
    t_start = time.time()

    try:
        while True:
            ret, frame = cap.read()
            if not ret:
                break

            should_process = (frame_idx % max(1, frame_skip) == 0) or (last_annotated is None)
            if should_process:
                annotated, _, warnings = pipeline.process_frame(
                    frame, frame_idx=frame_idx, total_frames=total_frames
                )
                last_annotated = annotated
                if warnings:
                    for w in warnings:
                        recent_alerts.insert(0, f"Frame {frame_idx}: {w}")
                    recent_alerts = recent_alerts[:8]
            else:
                annotated = last_annotated

            writer.write(annotated)

            if frame_idx % 5 == 0 or frame_idx == total_frames - 1:
                rgb_preview = cv2.cvtColor(annotated, cv2.COLOR_BGR2RGB)
                frame_placeholder.image(rgb_preview, caption=f"Frame {frame_idx + 1}/{total_frames}", use_container_width=True)
                if recent_alerts:
                    alert_placeholder.warning("\n\n".join(recent_alerts))
                else:
                    alert_placeholder.success("No active collision warnings.")

            frame_idx += 1
            pct = min(1.0, frame_idx / max(1, total_frames))
            progress_bar.progress(pct, text=f"Processing frame {frame_idx}/{total_frames}...")

            if max_frames > 0 and frame_idx >= max_frames:
                break
    finally:
        cap.release()
        writer.release()

    t_elapsed = time.time() - t_start
    avg_fps = frame_idx / max(t_elapsed, 1e-6)
    report_files = pipeline.report_gen.generate_report(os.path.basename(video_path), t_elapsed, avg_fps)

    progress_bar.progress(1.0, text=f"Complete! Processed {frame_idx} frames in {t_elapsed:.1f}s ({avg_fps:.1f} FPS).")

    summary_data = read_json_safe(report_files["json"])

    frame_df = read_csv_safe(report_files.get("frame_csv"))
    inc_path = report_files.get("incidents_csv") or report_files.get("incident_csv")
    incident_df = read_csv_safe(inc_path)

    st.success(f"Run complete: {frame_idx} frames processed at {avg_fps:.2f} FPS.")

    playable_video_path = ensure_browser_playable_mp4(output_video_path, os.path.getmtime(output_video_path))
    st.subheader("Annotated HUD Output Video")
    st.video(playable_video_path)

    render_analytics_dashboard(summary_data, frame_df, incident_df)

    st.subheader("Downloads & Annotated Output")
    d1, d2, d3 = st.columns(3)
    with open(playable_video_path, "rb") as vf:
        d1.download_button("Download Annotated Video (.mp4)", vf.read(), file_name="adas_annotated.mp4", mime="video/mp4")
    with open(report_files["markdown"], "rb") as mf:
        d2.download_button("Download Safety Report (.md)", mf.read(), file_name="perception_summary.md", mime="text/markdown")
    with open(report_files["json"], "rb") as jf:
        d3.download_button("Download Telemetry (.json)", jf.read(), file_name="perception_summary.json", mime="application/json")


def main():
    st.title("Autonomous Driving Perception System")
    st.caption(
        "Real-time monocular ADAS perception (YOLO11 + MiDaS Depth + Pinhole Distance Fusion + "
        "IOU/Centroid Tracking + TTC Collision Alerts) — Hackathon 2026 Web MVP"
    )

    with st.sidebar:
        st.header("Pipeline Configuration")
        preset = st.selectbox(
            "Performance Preset",
            ["Fast Demo (CPU-friendly)", "Balanced Quality", "Custom"],
            index=0,
            help="Switch presets to automatically tune speed vs. accuracy, or pick Custom to adjust every parameter.",
        )

        preset_defaults = {
            "Fast Demo (CPU-friendly)": {
                "model": "yolo11n.pt",
                "imgsz": 480,
                "detect_interval": 5,
                "depth_interval": 5,
                "max_frames": 30,
                "frame_skip": 2,
            },
            "Balanced Quality": {
                "model": "yolo11s.pt",
                "imgsz": 640,
                "detect_interval": 4,
                "depth_interval": 3,
                "max_frames": 90,
                "frame_skip": 1,
            },
            "Custom": {
                "model": "yolo11n.pt",
                "imgsz": 480,
                "detect_interval": 5,
                "depth_interval": 5,
                "max_frames": 30,
                "frame_skip": 1,
            },
        }[preset]

        is_custom = preset == "Custom"
        model_options = ["yolo11n.pt", "yolo11s.pt"]
        model_choice = st.selectbox(
            "YOLO Model",
            model_options,
            index=model_options.index(preset_defaults["model"]),
            disabled=not is_custom,
            key=f"model_{preset}",
        )
        imgsz = st.select_slider(
            "YOLO Input Size",
            options=[480, 640, 960],
            value=preset_defaults["imgsz"],
            disabled=not is_custom,
            key=f"imgsz_{preset}",
        )
        detect_interval = st.slider(
            "Detect Every N Frames",
            1, 8, preset_defaults["detect_interval"],
            disabled=not is_custom,
            key=f"detect_{preset}",
        )
        depth_interval = st.slider(
            "Depth Every N Frames",
            1, 8, preset_defaults["depth_interval"],
            disabled=not is_custom,
            key=f"depth_{preset}",
        )
        max_frames = st.slider(
            "Max Frames to Process",
            15, 300, preset_defaults["max_frames"], step=15,
            disabled=not is_custom,
            key=f"frames_{preset}",
        )

        conf_threshold = st.slider("Confidence Threshold", 0.25, 0.85, 0.50, 0.05)
        fov_deg = st.slider("Camera Horizontal FOV (deg)", 50.0, 110.0, 70.0, 5.0)
        frame_skip = st.slider(
            "Frame Skip",
            1, 4, preset_defaults["frame_skip"],
            disabled=not is_custom,
            key=f"skip_{preset}",
        )

        st.divider()
        st.markdown(
            "**Existing CLI Preserved:**\n"
            "`python main.py --source driving.mp4 --output out.mp4`"
        )

    tab_demo, tab_video, tab_image = st.tabs([
        "Instant Demo & Analytics",
        "Live Dashcam Video Analyzer",
        "Road-Scene Image Inspector",
    ])

    with tab_demo:
        st.subheader("Pre-Computed Drive Telemetry & Safety Report")
        artifacts = find_demo_artifacts()
        if artifacts.get("json"):
            try:
                if artifacts.get("video") and os.path.exists(artifacts["video"]):
                    st.markdown("#### Annotated HUD Preview Video")
                    playable_demo = ensure_browser_playable_mp4(
                        artifacts["video"], os.path.getmtime(artifacts["video"])
                    )
                    st.video(playable_demo)

                summary_data = read_json_safe(artifacts["json"])
                frame_df = read_csv_safe(artifacts.get("frame_csv"))
                incident_df = read_csv_safe(artifacts.get("incident_csv"))

                render_analytics_dashboard(summary_data, frame_df, incident_df)

                dl1, dl2, dl3 = st.columns(3)
                if artifacts.get("md"):
                    with open(artifacts["md"], "rb") as mf:
                        dl1.download_button("Download Markdown Report", mf.read(), file_name=os.path.basename(artifacts["md"]), mime="text/markdown")
                if artifacts.get("json"):
                    with open(artifacts["json"], "rb") as jf:
                        dl2.download_button("Download JSON Telemetry", jf.read(), file_name=os.path.basename(artifacts["json"]), mime="application/json")
                if artifacts.get("incident_csv"):
                    with open(artifacts["incident_csv"], "rb") as icf:
                        dl3.download_button("Download Incidents CSV", icf.read(), file_name=os.path.basename(artifacts["incident_csv"]), mime="text/csv")
            except Exception as exc:
                st.warning(f"Could not load pre-computed demo artifacts: {exc}")
        else:
            st.info("No pre-computed reports found in `outputs/`. Upload a video or image in the other tabs to run live perception!")

    with tab_video:
        st.subheader("Analyze a Dashcam Video")
        local_samples = find_local_sample_videos()
        source_options = (["Default Demo Video"] if local_samples else []) + ["Upload Video File"]
        source_mode = st.radio(
            "Video Source",
            source_options,
            horizontal=True,
        )

        selected_video_path = None
        if source_mode == "Default Demo Video" and local_samples:
            sample_names = [os.path.basename(p) for p in local_samples]
            default_idx = sample_names.index("twst vid01.mp4") if "twst vid01.mp4" in sample_names else 0
            chosen = st.selectbox("Select Demo Video", sample_names, index=default_idx)
            selected_video_path = os.path.join(BASE_DIR, chosen)
        else:
            uploaded_vid = st.file_uploader("Upload dashcam video (.mp4, .avi, .mov)", type=["mp4", "avi", "mov"])
            if uploaded_vid is not None:
                tmp_vid = tempfile.NamedTemporaryFile(delete=False, suffix=os.path.splitext(uploaded_vid.name)[1])
                tmp_vid.write(uploaded_vid.read())
                tmp_vid.close()
                selected_video_path = tmp_vid.name

        if selected_video_path and os.path.exists(selected_video_path):
            with st.expander("Input Video Preview", expanded=True):
                playable_input = ensure_browser_playable_mp4(
                    selected_video_path, os.path.getmtime(selected_video_path)
                )
                st.video(playable_input)

            if st.button("Run ADAS Perception Pipeline", type="primary"):
                run_video_analysis(
                    video_path=selected_video_path,
                    model_path=model_choice,
                    depth_model="MiDaS_small",
                    conf=conf_threshold,
                    fov=fov_deg,
                    detect_interval=detect_interval,
                    depth_interval=depth_interval,
                    imgsz=imgsz,
                    max_frames=max_frames,
                    frame_skip=frame_skip,
                )

    with tab_image:
        st.subheader("Instant Single-Frame Hazard & Distance Inspector")
        img_source_opts = (["Sample Road Frame (Demo Video)"] if local_samples else []) + ["Upload Image File"]
        img_mode = st.radio("Image Source", img_source_opts, horizontal=True, key="img_src_mode")

        bgr_img = None
        if img_mode == "Sample Road Frame (Demo Video)" and local_samples:
            sample_vid = os.path.join(
                BASE_DIR,
                "twst vid01.mp4" if any(os.path.basename(p) == "twst vid01.mp4" for p in local_samples)
                else os.path.basename(local_samples[0]),
            )
            frame_num = st.slider("Pick Frame # from Demo Video", 0, 500, 120, step=10)
            cap = cv2.VideoCapture(sample_vid)
            cap.set(cv2.CAP_PROP_POS_FRAMES, frame_num)
            ok, frame_read = cap.read()
            cap.release()
            if ok:
                bgr_img = frame_read
        else:
            uploaded_img = st.file_uploader("Upload a road-scene image (.jpg, .jpeg, .png)", type=["jpg", "jpeg", "png"])
            if uploaded_img is not None:
                file_bytes = np.asarray(bytearray(uploaded_img.read()), dtype=np.uint8)
                bgr_img = cv2.imdecode(file_bytes, cv2.IMREAD_COLOR)
                if bgr_img is None:
                    st.error("Could not decode the uploaded image.")

        if bgr_img is not None:
            with st.spinner("Running YOLO11 + MiDaS depth + distance fusion..."):
                tmp_out = tempfile.mkdtemp(prefix="adas_img_")
                pipeline = load_pipeline(
                    model_path=model_choice,
                    depth_model="MiDaS_small",
                    conf_threshold=conf_threshold,
                    fov_deg=fov_deg,
                    detect_interval=1,
                    depth_interval=1,
                    imgsz=imgsz,
                    output_dir=tmp_out,
                )
                pipeline.tracker = CentroidIOUTracker()
                pipeline.report_gen = PerceptionReportGenerator(output_dir=tmp_out)
                annotated, fused, warnings = pipeline.process_frame(bgr_img, frame_idx=0, total_frames=1)

            c_orig, c_ann = st.columns(2)
            c_orig.image(cv2.cvtColor(bgr_img, cv2.COLOR_BGR2RGB), caption="Original Road Scene", use_container_width=True)
            c_ann.image(cv2.cvtColor(annotated, cv2.COLOR_BGR2RGB), caption="ADAS Perception HUD", use_container_width=True)

            if warnings:
                for w in warnings:
                    st.error(w)
            else:
                st.success("No immediate collision threats detected.")

            if fused:
                rows = [
                    {
                        "Track ID": obj.track_id,
                        "Class": obj.class_name,
                        "Confidence": round(obj.confidence, 2),
                        "Est. Distance (m)": round(obj.distance_m, 2),
                        "Lane": obj.lane_position,
                        "Risk": obj.risk_level.upper(),
                    }
                    for obj in fused
                ]
                st.dataframe(pd.DataFrame(rows), use_container_width=True)
            else:
                st.info("No road objects detected above the current confidence threshold.")


if __name__ == "__main__":
    main()
