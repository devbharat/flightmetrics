from __future__ import annotations
from typing import Tuple
import numpy as np

def footprint_polygon(
    dem, pose, camera, mean_res_m: float, tol_xy: float, max_iter: int
):
    """
    Compute the footprint polygon (shapely-like) of an image over the terrain DEM.

    Parameters
    ----------
    dem : DEM
        DEM object with arr, transform, crs.
    pose : Pose
        Exterior orientation in DEM CRS (or with convertible CRS).
    camera : CameraModel
        Camera model.
    mean_res_m : float
        Target ground sampling along edges for sampling density.
    tol_xy : float
        Convergence threshold for ray-ground iteration.
    max_iter : int
        Maximum iterations for ray-ground intersection.

    Returns
    -------
    poly : Any
        A polygon object (ideally shapely.geometry.Polygon) in DEM CRS.

    Notes
    -----
    - This function orchestrates: determine Z under projection center (if pose z is AGL),
      build image edge points in camera coords, iteratively intersect rays with DEM
      to get ground vertices, and return a polygon.
    - The actual geometry type is left abstract here to avoid hard dependencies
      in the stub; the implementation will use shapely.
    """
    raise NotImplementedError

def coarse_bbox_at_zmin(
    dem, pose, camera
) -> Tuple[float, float, float, float]:
    """
    Compute a conservative XY bounding box by projecting image corners to a plane at Zmin.

    Parameters
    ----------
    dem : DEM
        DEM object.
    pose : Pose
        Exterior orientation.
    camera : CameraModel
        Camera model.

    Returns
    -------
    bbox : (minx, miny, maxx, maxy)
        Conservative bounds in DEM CRS used for pose culling against tiles.

    Notes
    -----
    This culling box drastically reduces per-window pose candidates and speeds up
    the windowed pipeline.
    """
    raise NotImplementedError
