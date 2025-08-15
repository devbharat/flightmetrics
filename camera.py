from __future__ import annotations
from dataclasses import dataclass

@dataclass(frozen=True)
class CameraModel:
    """
    CameraModel(focal_length_m, px_size_x_m, px_size_y_m, width_px, height_px)

    Immutable camera model with explicit units. Pixel pitch can be anisotropic.

    Parameters
    ----------
    focal_length_m : float
        Focal length in meters.
    px_size_x_m : float
        Pixel size along image x (columns) in meters.
    px_size_y_m : float
        Pixel size along image y (rows) in meters.
    width_px : int
        Number of pixels along image x (columns).
    height_px : int
        Number of pixels along image y (rows).

    Notes
    -----
    - The camera coordinate system assumes:
        * +x to the right in image, +y down in image, +z pointing from sensor towards the scene,
          with the principal point at (0, 0, 0) and the image plane at z = -f (photogrammetry sign convention).
      Only the sign of z matters for the projection formulas; the library adheres to the same convention
      as used in the upstream QGIS plugin we conceptually reimplement.
    - Provide pixels sizes per axis even if your sensor has square pixels (set them equal).
    """

    focal_length_m: float
    px_size_x_m: float
    px_size_y_m: float
    width_px: int
    height_px: int

    def __post_init__(self) -> None:
        if self.focal_length_m <= 0:
            raise ValueError("focal_length_m must be > 0")
        if self.px_size_x_m <= 0 or self.px_size_y_m <= 0:
            raise ValueError("pixel sizes must be > 0")
        if self.width_px <= 0 or self.height_px <= 0:
            raise ValueError("image width/height must be > 0")

    # Light stubs to be implemented later (documented API surface)

    def ground_dims_nadir(self, W_m: float) -> tuple[float, float]:
        """
        Compute ground footprint dimensions (Lx, Ly) in meters for a nadir image
        at orthogonal range W_m (distance from projection center to ground along camera axis).

        Parameters
        ----------
        W_m : float
            Orthogonal distance from camera to ground (Zs - Zg) in meters.

        Returns
        -------
        (Lx, Ly) : tuple[float, float]
            Ground footprint width (x) and height (y) in meters.

        Notes
        -----
        Lx = width_px * px_size_x_m * W_m / f
        Ly = height_px * px_size_y_m * W_m / f
        """
        raise NotImplementedError
