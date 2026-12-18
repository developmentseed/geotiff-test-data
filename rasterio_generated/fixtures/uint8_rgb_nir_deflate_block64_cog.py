"""Generate an RGB COG with a fourth band labeled NIR in GDAL metadata."""

from pathlib import Path

import numpy as np
from rasterio.enums import ColorInterp

from rasterio_generated.write_utils import write_cog


def generate(output_path: Path) -> None:
    """Write a 128x128 RGB + NIR image with one overview."""
    y, x = np.indices((128, 128), dtype=np.uint8)
    data = np.stack([x, y, np.full_like(x, 128), 255 - x])

    write_cog(
        output_path,
        data,
        blocksize=64,
        compress="DEFLATE",
        colorinterp=[
            ColorInterp.red,
            ColorInterp.green,
            ColorInterp.blue,
            ColorInterp.nir,
        ],
    )
