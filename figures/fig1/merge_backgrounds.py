'''
Merges two background images into one image.
'''
import sys

import numpy as np
from PIL import Image

THRESHOLD = 5             # inverted pixels >= this value are colored
RED = (230, 97, 0)         # image 1: burnt orange
GREEN = (30, 136, 229)     # image 2: medium blue
OVERLAP = (74, 20, 90)     # both: dark plum

def load_mask(path):
    """Load an 8-bit greyscale TIFF, invert it, return the pixels to color."""
    with Image.open(path) as img:
        if img.mode not in ("L", "P"):
            sys.exit(f"{path}: expected 8-bit greyscale, got mode '{img.mode}'")
        # "P" (palette) stores indices: convert to get the displayed grey levels
        data = np.array(img.convert("L"))
    inverted = 255 - data
    return inverted >= THRESHOLD

folder = ''
filename1 = folder+'background_uint8_0000660.tiff'
filename2 = folder+'background_uint8_0000720.tiff' # 5 min later
output = folder+'merged.tiff'

mask1 = load_mask(filename1)
mask2 = load_mask(filename2)

# Start with a white RGB image, then paint the signal
merged = np.full((*mask1.shape, 3), 255, dtype=np.uint8)
merged[mask1] = RED
merged[mask2] = GREEN
merged[mask1 & mask2] = OVERLAP

Image.fromarray(merged).save(output, compression="tiff_deflate")