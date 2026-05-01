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

# Create the plot
plt.figure(figsize=(10, 8))
# 'terrain' or 'viridis' are great for DTMs
img = plt.imshow(raster_data, cmap='terrain')

plt.colorbar(img, label='Elevation (m)')
plt.title('Columbia Valley DTM - 2020')
plt.axis('off') # Optional: hides pixel coordinates
plt.show()
