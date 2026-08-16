"""
depth_estimator.py
Step 2: Monocular depth estimation using MiDaS (open-source, no LiDAR needed).

MiDaS outputs a *relative* inverse-depth map: higher pixel value = closer
to the camera, lower value = farther away. It is NOT metric on its own.
We use it here as:
  (a) a dense per-pixel "closer/farther" map for visualization and
      sanity-checking, and
  (b) a secondary distance cue (relative ranking) that fusion.py
      cross-checks against the geometric distance estimate.
"""

import numpy as np
import cv2
import torch


class DepthEstimator:
    """
    Wrapper around a MiDaS small model (DPT_Hybrid is more accurate but
    heavier; MiDaS_small is fast enough for near real-time on CPU).
    """

    def __init__(self, model_type: str = "MiDaS_small", device: str = "cpu"):
        self.device = torch.device(device)
        self.model_type = model_type

        self.model = torch.hub.load("intel-isl/MiDaS", model_type)
        self.model.to(self.device)
        self.model.eval()

        midas_transforms = torch.hub.load("intel-isl/MiDaS", "transforms")
        if model_type in ("DPT_Large", "DPT_Hybrid"):
            self.transform = midas_transforms.dpt_transform
        else:
            self.transform = midas_transforms.small_transform

    def estimate(self, frame_bgr: np.ndarray) -> np.ndarray:
        """
        Returns a 2D float32 array, same H x W as the input frame, where
        higher values = closer to camera (relative inverse depth).
        """
        img_rgb = cv2.cvtColor(frame_bgr, cv2.COLOR_BGR2RGB)
        input_batch = self.transform(img_rgb).to(self.device)

        with torch.no_grad():
            prediction = self.model(input_batch)
            prediction = torch.nn.functional.interpolate(
                prediction.unsqueeze(1),
                size=frame_bgr.shape[:2],
                mode="bicubic",
                align_corners=False,
            ).squeeze()

        depth_map = prediction.cpu().numpy()
        return depth_map

    @staticmethod
    def normalize_for_display(depth_map: np.ndarray) -> np.ndarray:
        """Normalize a raw depth map to 0-255 uint8 for visualization."""
        d_min, d_max = depth_map.min(), depth_map.max()
        if d_max - d_min < 1e-6:
            return np.zeros_like(depth_map, dtype=np.uint8)
        norm = (depth_map - d_min) / (d_max - d_min)
        return (norm * 255).astype(np.uint8)
