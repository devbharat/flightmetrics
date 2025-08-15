from __future__ import annotations
import numpy as np

def rotation_matrix(omega_deg: float, phi_deg: float, kappa_deg: float) -> np.ndarray:
    """
    Construct the 3x3 rotation matrix R(ω, φ, κ) following photogrammetric convention.

    Parameters
    ----------
    omega_deg, phi_deg, kappa_deg : float
        Rotations about image x, y, z axes respectively (degrees).

    Returns
    -------
    R : (3, 3) ndarray
        Rotation matrix such that a vector in camera coords v_c is mapped to world
        via v_w = R @ v_c when added to the projection center coordinates.

    Notes
    -----
    Matches the convention used by the QGIS plugin we conceptually reimplement:

        R = [  cp*ck,           -cp*sk,           sp     ]
            [ so*sp*ck+co*sk,  -so*sp*sk+co*ck,  -so*cp ]
            [ -co*sp*ck+so*sk,  co*sp*sk+so*ck,   co*cp ]

      where c = cos, s = sin, o=omega, p=phi, k=kappa.
    """
    o, p, k = np.radians([omega_deg, phi_deg, kappa_deg])
    co, so = np.cos(o), np.sin(o)
    cp, sp = np.cos(p), np.sin(p)
    ck, sk = np.cos(k), np.sin(k)
    R = np.array([
        [ cp*ck,           -cp*sk,           sp     ],
        [ so*sp*ck+co*sk,  -so*sp*sk+co*ck,  -so*cp ],
        [ -co*sp*ck+so*sk,  co*sp*sk+so*ck,   co*cp ]
    ], dtype=np.float64)
    return R

def image_plane_points_edges(cam, W_m: float, mean_res_m: float) -> np.ndarray:
    """
    Return (N, 3) array of image edge points in camera coordinates (x, y, z=-f).

    Parameters
    ----------
    cam : CameraModel
        Camera model.
    W_m : float
        Orthogonal range to ground plane used to estimate edge sampling density.
    mean_res_m : float
        DEM mean pixel size (meters); used to set edge sampling point spacing.

    Returns
    -------
    xyf : (N, 3) ndarray
        Points along the four edges of the image in camera coordinates.

    Notes
    -----
    This is a helper to be used by iterative ray–DEM intersection when building
    a footprint polygon. The final function lives in `footprint.py`.
    """
    raise NotImplementedError

def iterative_ray_dem_intersection(
    R: np.ndarray,
    Xs: float, Ys: float, Zs: float,
    xyf: np.ndarray,
    sample_dem: callable,
    tol_xy: float = 0.05,
    max_iter: int = 50
) -> np.ndarray:
    """
    Compute ground intersection points of rays from projection center through `xyf`.

    Parameters
    ----------
    R : (3, 3) ndarray
        Rotation matrix for the pose.
    Xs, Ys, Zs : float
        Projection center world coordinates (meters, ASL).
    xyf : (N, 3) ndarray
        Image points in camera coords (x, y, z=-f).
    sample_dem : callable
        Function taking arrays of (x, y) and returning ground Z at those coordinates,
        in the same CRS as (Xs, Ys).
    tol_xy : float
        Convergence threshold in XY (meters).
    max_iter : int
        Maximum number of iterations.

    Returns
    -------
    XY : (N, 2) ndarray
        Ground intersection coordinates (meters).

    Notes
    -----
    Algorithm:
      - Initialize Z to DEM at projection center or local min;
      - Iterate: project to ground using collinearity, sample DEM Z at new XY,
        stop when max(||ΔXY||) < tol_xy or after max_iter.
    """
    raise NotImplementedError
