from __future__ import annotations
from dataclasses import dataclass
from typing import Tuple, Iterator, Any
import numpy as np

try:
    from affine import Affine
except Exception:
    # Minimal placeholder if affine is not available at authoring time.
    class Affine:  # type: ignore
        """Placeholder; install 'affine' or rasterio to use this in practice."""
        def __init__(self, *args, **kwargs): ...

@dataclass
class DEM:
    """
    DEM(arr, transform, crs, nodata=None)

    Lightweight wrapper for a DEM grid and its georeferencing.

    Parameters
    ----------
    arr : numpy.ndarray
        2D array of elevations (shape: (rows, cols)). May be masked by 'nodata'.
    transform : Affine
        Affine transform mapping pixel coordinates (col, row) to world coordinates (x, y).
        **Convention:** Pixel centers are at (col + 0.5, row + 0.5) under this transform.
    crs : Any
        Coordinate reference system descriptor (e.g., rasterio CRS or EPSG int).
    nodata : float | int | None
        No-data value. If provided, consider using a masked array upstream.

    Notes
    -----
    - The library assumes metric units for distances; if 'crs' is geographic (degrees),
      reproject the DEM to a local metric CRS before running metrics.
    """
    arr: np.ndarray
    transform: Affine
    crs: Any
    nodata: float | int | None = None

    # ---- Convenience properties ----
    @property
    def shape(self) -> Tuple[int, int]:
        return self.arr.shape

    @property
    def height(self) -> int:
        return int(self.arr.shape[0])

    @property
    def width(self) -> int:
        return int(self.arr.shape[1])

    # ---- Windowed iteration (stub) ----
    def windows(self, tile: Tuple[int, int] = (1024, 1024), overlap: int = 32) -> Iterator[Tuple[slice, slice]]:
        """
        Yield row/col slices covering the DEM in tiles with optional overlap.

        Parameters
        ----------
        tile : (int, int)
            (tile_rows, tile_cols)
        overlap : int
            Number of pixels to overlap adjacent tiles by (to avoid edge artifacts).

        Yields
        ------
        (rows, cols) : tuple[slice, slice]
            Slices that can be applied to `arr` to extract the tile.
        """
        raise NotImplementedError

    # ---- Reprojection (stub) ----
    def reproject_to_metric(self, dst_crs: Any | None = None) -> "DEM":
        """
        Return a DEM reprojected to a metric CRS suitable for geometric computations.

        Parameters
        ----------
        dst_crs : Any | None
            Optional target CRS. If None, pick an appropriate local projected CRS
            (e.g., UTM zone of the DEM centroid).

        Returns
        -------
        DEM
            New DEM in metric CRS.
        """
        raise NotImplementedError
