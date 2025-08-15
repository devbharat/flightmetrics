from __future__ import annotations
from typing import Any, Tuple

def is_geographic(crs: Any) -> bool:
    """
    Return True if the CRS is geographic (degrees-based).

    Notes
    -----
    Implementation should rely on rasterio/pyproj CRS introspection.
    """
    raise NotImplementedError

def choose_local_metric_crs(crs: Any, bounds_xy: Tuple[float, float, float, float]) -> Any:
    """
    Choose a suitable local metric CRS for the given source CRS and bounds,
    e.g., UTM zone covering the centroid.

    Parameters
    ----------
    crs : Any
        Source CRS descriptor.
    bounds_xy : tuple[float, float, float, float]
        (minx, miny, maxx, maxy) in source CRS.

    Returns
    -------
    Any
        Target metric CRS descriptor.
    """
    raise NotImplementedError

def transformer(src_crs: Any, dst_crs: Any):
    """
    Return a callable (x, y) -> (X, Y) that transforms coordinates from src to dst.

    Notes
    -----
    Implement using pyproj.Transformer with always_xy=True for consistency.
    """
    raise NotImplementedError
