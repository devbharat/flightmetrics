from __future__ import annotations
from dataclasses import dataclass
from typing import Any, Iterable, Tuple
import numpy as np

@dataclass
class Raster:
    """
    Generic raster container used for outputs.

    Attributes
    ----------
    arr : np.ndarray
        2D array of data.
    transform : Any
        Affine transform (pixel centers).
    crs : Any
        Coordinate reference system descriptor.
    nodata : float | int | None
        No-data value.
    """
    arr: np.ndarray
    transform: Any
    crs: Any
    nodata: float | int | None = None

def compute_metrics(
    dem,
    poses: Iterable,
    camera,
    *,
    out_dtype: str = "float32",
    window: Tuple[int, int] = (1024, 1024),
    overlap_px: int = 32,
    tol_xy: float = 0.05,
    max_iter: int = 50,
    return_arrays: bool = False,
    out_paths: dict[str, str] | None = None
):
    """
    Compute overlap count and effective GSD rasters aligned to the DEM grid.

    Parameters
    ----------
    dem : DEM
        Input DEM (preferably metric CRS).
    poses : Iterable[Pose]
        Sequence of exterior orientations. Poses should be convertible to DEM CRS.
    camera : CameraModel
        Camera model.
    out_dtype : str
        Output dtype for GSD raster (e.g., "float32").
    window : (int, int)
        Processing tile size (rows, cols).
    overlap_px : int
        Tile overlap in pixels to mitigate edge effects.
    tol_xy : float
        Convergence threshold for footprint intersection (meters).
    max_iter : int
        Max iterations for footprint intersection.
    return_arrays : bool
        If True, return in-memory arrays for small DEMs instead of writing to disk.
    out_paths : dict | None
        Optional paths for output GeoTIFFs: {"overlap": "path.tif", "gsd": "path.tif"}.

    Returns
    -------
    (overlap_raster, gsd_raster) : tuple[Raster, Raster] or descriptors if written to disk.

    Pipeline
    --------
    1) Ensure DEM is in a metric CRS (reproject if needed).
    2) Precompute per-pose invariants (R, camera axis point, coarse Zmin bbox).
    3) Iterate DEM in windows:
        a) Cull candidate poses by coarse bbox vs window bounds.
        b) For each pose: compute footprint polygon, rasterize to mask, compute GSD window.
        c) Accumulate: overlap += mask; gsd_min = min(gsd_min, gsd_pose) within mask.
    4) Stitch/write tiled outputs.

    Notes
    -----
    - This is the orchestrator; it delegates to `footprint`, `rasterize`, and `gsd`.
    - A streaming writer to tiled GeoTIFFs is recommended for large DEMs.
    """
    raise NotImplementedError
