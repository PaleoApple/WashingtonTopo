import rasterio
from rasterio.enums import Resampling
import matplotlib.pyplot as plt
import numpy as np

file_path = '../topos/datasetsB/columbia_valley_fema_south_2020/dtm/columbia_valley_fema_south_2020_dtm_600.tif'


# Set downsample factor (0.1 = 10% of original size)
upscale_factor = 0.01 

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


import plotly.graph_objects as go

# ... (Keep your existing rasterio setup and upscale_factor logic) ...

# Plotly 3D Integration
# Use the downsampled raster_data you already created
fig = go.Figure(data=[go.Surface(
    z=raster_data, 
    colorscale='magma' # Matches your requested 'cool' cmap
)])

fig.update_layout(
    title='3D DTM: Columbia Valley (Downsampled)',
    scene=dict(
        xaxis_title='X (Pixels)',
        yaxis_title='Y (Pixels)',
        zaxis_title='Elevation',
        # Terrain looks like needles without flattening the Z-axis
        aspectratio=dict(x=1, y=1, z=0.2) 
    ),
    margin=dict(l=0, r=0, b=0, t=40)
)

fig.show()
