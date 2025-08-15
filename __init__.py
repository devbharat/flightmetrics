"""
flightmetrics — scalable photogrammetric flight quality metrics.

Public API:
- CameraModel: dataclass describing the camera geometry
- Pose: dataclass for exterior orientation (x, y, z, ω, φ, κ)
- DEM: dataclass describing the raster grid and its georeferencing
- compute_metrics: orchestrates overlap and effective GSD raster computation
"""
from .camera import CameraModel
from .poses import Pose
from .dem import DEM
from .mosaic import compute_metrics

__all__ = ["CameraModel", "Pose", "DEM", "compute_metrics"]
