import rasterio
from rasterio.enums import Resampling
import matplotlib.pyplot as plt
import numpy as np

file_path = '../topos/datasetsB/columbia_valley_fema_south_2020/dtm/columbia_valley_fema_south_2020_dtm_600.tif'


# Set downsample factor (0.1 = 10% of original size)
upscale_factor = 0.1 

with rasterio.open(file_path) as src:
    # Calculate the new shape
    new_height = int(src.height * upscale_factor)
    new_width = int(src.width * upscale_factor)
    
    # Read and downsample on the fly
    raster_data = src.read(
        1,
        out_shape=(new_height, new_width),
        resampling=Resampling.bilinear
    )
    
    # Handle NoData values
    nodata = src.nodata
    raster_data = np.where(raster_data == nodata, np.nan, raster_data)

from rasterio.windows import Window

# Window(column_start, row_start, width, height)
target_window = Window(10000, 10000, 4000, 3000)

with rasterio.open(file_path) as src:
    subset = src.read(1, window=target_window)
    
# --- Replacement for your plotting section ---

# 1. Define resolution and DPI
width_px, height_px = 1920, 1200
dpi = 100  # Adjusting DPI manages the math: 1920/100 = 19.2 inches

# 2. Create a figure with the exact aspect ratio
fig = plt.figure(figsize=(width_px / dpi, height_px / dpi), dpi=dpi)

# 3. Add an axis that spans the entire figure (no borders)
ax = plt.Axes(fig, [0., 0., 1., 1.])
ax.set_axis_off()
fig.add_axes(ax)

# 4. Display the data
# aspect='auto' ensures it fills the 1920x1200 frame even if the data isn't that shape
ax.imshow(subset, cmap='cool', aspect='auto')

# 5. Save directly to file
plt.savefig('topo_wallpaper.png', dpi=dpi)
print("Wallpaper saved as topo_wallpaper.png")

# Optional: keep 
