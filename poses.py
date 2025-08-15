from __future__ import annotations
from dataclasses import dataclass
from typing import Any

@dataclass
class Pose:
    """
    Pose(x, y, z, omega_deg, phi_deg, kappa_deg, is_z_asl=True, crs=None)

    Exterior orientation of an image.

    Parameters
    ----------
    x, y : float
        Horizontal world coordinates in the DEM CRS (meters if DEM is metric).
    z : float
        Height. Interpreted as ASL if is_z_asl=True, else AGL.
    omega_deg : float
        Rotation about camera x-axis, degrees.
    phi_deg : float
        Rotation about camera y-axis, degrees.
    kappa_deg : float
        Rotation about camera z-axis, degrees.
    is_z_asl : bool
        If True, z is absolute height (e.g., ellipsoidal or geoid-referenced).
        If False, z is altitude above ground; the library will add terrain height
        under the projection center before geometry computations.
    crs : Any
        Optional coordinate reference system for this pose if different from the DEM.

    Notes
    -----
    The same (ω, φ, κ) convention is used as in classical photogrammetry and in the
    QGIS plugin we reimplement: ω around image x, φ around image y, κ around image z.
    """
    x: float
    y: float
    z: float
    omega_deg: float
    phi_deg: float
    kappa_deg: float
    is_z_asl: bool = True
    crs: Any | None = None

    # Light helper stubs

    def as_asl_height(self, dem_value_under_pc: float) -> float:
        """
        Return ASL height of the projection center given the DEM height under the center.

        Parameters
        ----------
        dem_value_under_pc : float
            Ground elevation (ASL) at (x, y).

        Returns
        -------
        z_asl : float
            Absolute height of projection center.
        """
        raise NotImplementedError
