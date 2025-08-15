from __future__ import annotations
from typing import Any, Tuple
import numpy as np

def open_dem(path: str):
    """
    Open a DEM from path and return a DEM object.

    Notes
    -----
    Implementation should use rasterio to read the first band, transform, crs, nodata.
    """
    raise NotImplementedError

def write_geotiff(
    path: str,
    arr: np.ndarray,
    transform: Any,
    crs: Any,
    nodata: float | int | None,
    dtype: str = "float32",
    compress: str = "deflate",
    tiled: bool = True,
    blocksize: int = 512
) -> None:
    """
    Write a single-band GeoTIFF with good defaults for large rasters.

    Parameters
    ----------
    path : str
        Output path.
    arr : ndarray
        2D array.
    transform : Affine
        Affine transform (pixel centers).
    crs : Any
        Coordinate reference system descriptor.
    nodata : float | int | None
        No-data value to encode.
    dtype : str
        Raster data type (e.g., "float32").
    compress : str
        Compression (deflate, lzw, zstd, etc.).
    tiled : bool
        Whether to write tiled GeoTIFF.
    blocksize : int
        Tile/block size (power of two recommended).

    Notes
    -----
    Use rasterio.Env to set GDAL_TIFF_INTERNAL_MASK, BIGTIFF, NUM_THREADS, etc., as needed.
    """
    raise NotImplementedError

def decode_terrain_rgb(rgb: np.ndarray) -> np.ndarray:
    """
    Decode Mapbox Terrain‑RGB triplets into elevation in meters.

    Parameters
    ----------
    rgb : ndarray[..., 3] of uint8
        Terrain‑RGB values.

    Returns
    -------
    elev_m : ndarray[..., float32]
        Elevation in meters, using Mapbox's formula:
            elevation = (R*256*256 + G*256 + B) * 0.1 - 10000
    """
    rgb = rgb.astype(np.uint32)
    r, g, b = rgb[..., 0], rgb[..., 1], rgb[..., 2]
    elev = (r * 256 * 256 + g * 256 + b) * 0.1 - 10000.0
    return elev.astype(np.float32)
