# flightmetrics — Project Plan

**Goal:** A clean-room, scalable, and fast Python library to compute photogrammetric *overlap count* and *effective GSD (min‑GSD)* rasters over a terrain DEM from drone poses and a camera model.

---

## 1) High-level overview

**Inputs**
- **DEM** (GeoTIFF or in-memory array) + affine transform + CRS
- **Poses**: list of drone camera exterior parameters `(x, y, z, ω, φ, κ)`, with a flag whether `z` is ASL or AGL (per-pose granularity)
- **Camera model**: focal length, pixel pitch (x & y), image dimensions in pixels

**Outputs**
- **Overlap raster**: per-DEM-pixel integer count of how many images cover that location
- **Effective GSD raster**: per-DEM-pixel minimum GSD among all images covering that location
- (Optional) **Footprint polygons** for debugging

**Performance constraints**
- Must process **thousands to millions** of images against large DEMs
- **Windowed processing** (streaming tiling) with low memory overhead
- **Vectorized** math with NumPy; optional `numba` accelerators
- Minimal dependencies: `numpy`, `pyproj`, `rasterio` (or GDAL), `shapely` for geometry

---

## 2) Module breakdown & responsibilities

```
flightmetrics/
  __init__.py         # public API export surface
  camera.py           # CameraModel dataclass (units & validation)
  poses.py            # Pose dataclass + helpers (load/validate)
  dem.py              # DEM wrapper: data+transform+crs, windows, reprojection
  crs.py              # CRS utilities: ensure metric CRS, transformers
  geometry.py         # Rotation matrix, ray casting primitives
  footprint.py        # Build per-pose image footprint polygon via ray‑DEM intersection
  rasterize.py        # Rasterization of polygons to DEM grid masks
  gsd.py              # GSD computation (nadir & oblique)
  mosaic.py           # Orchestrates windowed processing & mosaics outputs
  io_raster.py        # Read/write rasters; Mapbox Terrain‑RGB decoder
```

### Data models
- `CameraModel`: immutable dataclass; all **meters** for focal & pixel size.
- `Pose`: dataclass; world `(x, y, z)` in DEM CRS; `is_z_asl`; angles in degrees (ω=omega / pitch around x, φ=phi / roll around y, κ=kappa / yaw around z).
- `DEM`: dataclass; `arr: np.ndarray`, `transform: Affine`, `crs`, `nodata`.

---

## 3) Control flow (compute_metrics)

ASCII sketch:

```
[DEM] --(ensure metric CRS)--> [DEM*] --(window generator)--> for each window W:
    candidate_poses = cull_by_coarse_bbox(poses, DEM*.zmin, W.bounds)
    initialize overlap_W=0, gsdmin_W=+inf
    for pose in candidate_poses:
        # Per-pose setup (precomputed outside loop if possible)
        R = rotation_matrix(ω,φ,κ)
        # Footprint on terrain
        poly = footprint_polygon(DEM*, pose, camera, mean_res~DEM.res)
        if not intersects(poly, W.bounds): continue
        mask = rasterize(poly, out_shape=W.shape, transform=W.transform)
        # GSD map over window (only where mask==1)
        gsd_W_pose = gsd_window(DEM_window, W.transform, pose, camera, mask)
        overlap_W += mask
        gsdmin_W   = minimum(gsdmin_W, gsd_W_pose, where=mask)
    write_window(overlap_W, gsdmin_W)  # tiled GeoTIFF, compressed
```

**Key accelerations**
- Reproject DEM to a **metric CRS** once; don’t do degree math.
- Precompute per‑pose invariants: rotation `R`, image center in world (`S + R*[0,0,-f]`), coarse bounding quad at **`Z_min`** to cull poses per window.
- Vectorized edge intersection for footprints (iterate until Δxy < `tol_xy` or `max_iter`).

---

## 4) Public API (first pass)

```python
from flightmetrics import CameraModel, Pose, DEM, compute_metrics

overlap, gsd_min = compute_metrics(
    dem: DEM,
    poses: list[Pose],
    camera: CameraModel,
    *,
    out_dtype: str = "float32",
    window: tuple[int, int] = (1024, 1024),
    overlap_px: int = 32,
    tol_xy: float = 0.05,
    max_iter: int = 50,
    return_arrays: bool = False,
    out_paths: dict | None = None,  # {"overlap": "overlap.tif", "gsd": "gsd.tif"}
)
```

**Return value**
- If `return_arrays=True`, returns in-memory rasters `(arr, transform, crs, nodata)`.
- Otherwise writes tiled GeoTIFFs to `out_paths` and returns lightweight descriptors.

---

## 5) Conventions & numerics

- **Units:** meters for geometry; GSD default in meters/px (option to convert to cm/px).
- **Transform:** we follow rasterio/GDAL affine; pixel **centers** at `(col+0.5, row+0.5)`.
- **Angles:** degrees; rotation order matches photogrammetric convention used by the original plugin (`omega` around x, `phi` around y, `kappa` around z).
- **DEM nodata:** excluded from overlap; GSD set to nodata where DEM has nodata or mask=0.
- **Footprint edge sampling density:** ≈ DEM resolution along ground edges.

---

## 6) Testing & validation (outline)

- Synthetic flat DEM with nadir poses → constant GSD; rectangular footprints of expected size.
- Oblique pose over flat DEM → GSD gradient matches tilt direction.
- Two overlapping images shifted by half-footprint → overlap=2 swath; min-GSD matches per-image.
- CRS: reprojected vs native metric DEM produce identical metric outputs (within tolerance).

---

## 7) Risks & mitigations

- **DEM in EPSG:4326**: auto‑warp to local metric CRS (UTM, or “auto:proj” near centroid).
- **Large image counts**: windowed streaming + per-pose coarse bbox culling.
- **DEM skew/rotation**: handle via full affine transforms; no assumptions about north-up.

---

## 8) Milestones

1. **Skeleton + stubs** (this commit) ✅
2. Implement `geometry.rotation_matrix` (done) & basic helpers
3. Implement `footprint_polygon` (ray–DEM intersection)
4. Implement `rasterize_polygon_to_mask`
5. Implement `gsd_window`
6. Implement `mosaic.compute_metrics` (windowed pipeline; write GeoTIFF)
7. Add unit tests & profiling; optional `numba` accelerations
8. Mapbox Terrain‑RGB decoder & tiling ingestion (optional)
