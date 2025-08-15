from __future__ import annotations
from typing import Any, Tuple
import numpy as np

def rasterize_polygon_to_mask(
    poly: Any, out_shape: Tuple[int, int], transform: "Affine"
) -> np.ndarray:
    """
    Rasterize a polygon geometry to a boolean mask in the target raster grid.

    Parameters
    ----------
    poly : Any
        Polygon geometry in raster CRS (e.g., shapely.geometry.Polygon).
    out_shape : (int, int)
        (rows, cols) of output mask.
    transform : Affine
        Affine transform of the target raster (pixel centers: (col+0.5,row+0.5)).

    Returns
    -------
    mask : ndarray[bool]
        True where the polygon covers the pixel, False elsewhere.

    Notes
    -----
    Implementation should rely on `rasterio.features.rasterize` for speed and correctness.
    """
    raise NotImplementedError
