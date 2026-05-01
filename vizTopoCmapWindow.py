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
target_window = Window(8000, 14000, 5000, 6000)

with rasterio.open(file_path) as src:
    subset = src.read(1, window=target_window)
    
plt.imshow(subset, cmap='cool')   #'terrain')
plt.show()
