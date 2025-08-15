from __future__ import annotations
import numpy as np

def gsd_window(
    dem_window: np.ndarray,
    transform,
    Xs: float, Ys: float, Zs: float,
    Xc: float, Yc: float, Zc: float,
    focal_length_m: float,
    px_size_x_m: float,
    px_size_y_m: float,
    mask: np.ndarray | None = None,
    out_units: str = "m"
) -> np.ndarray:
    """
    Compute per-pixel GSD over a DEM window for a single pose.

    Parameters
    ----------
    dem_window : (H, W) ndarray
        DEM elevations for the current window (meters, ASL).
    transform : Affine
        Window transform (pixel centers).
    Xs, Ys, Zs : float
        Projection center coordinates (meters, ASL).
    Xc, Yc, Zc : float
        Camera axis point (world coords) = S + R @ [0, 0, -f]^T
    focal_length_m : float
        Focal length (m).
    px_size_x_m, px_size_y_m : float
        Pixel sizes along x and y axes (m).
    mask : (H, W) ndarray[bool] | None
        Optional footprint mask; if provided, values outside are ignored.
    out_units : {"m", "cm"}
        Units for output GSD (meters per pixel or centimeters per pixel).

    Returns
    -------
    gsd : (H, W) ndarray
        Per-pixel GSD; set to +inf or nodata where outside mask or DEM nodata.

    Notes
    -----
    - For nadir (tilt = 0): GSD ≈ (Zs - Z) * px_size / f.
    - For oblique: apply the tilt-aware correction as in the upstream plugin:
        gsd = px_size * (W/f) * cos(beta - t) / cos(beta), where t is tilt angle
        between vertical and camera axis vector, and beta is the angle between
        vertical and the vector from S to the footpoint's projection on the
        "greatest fall line".
    - We will implement a numerically robust version and support anisotropic pixels.
    """
    raise NotImplementedError
