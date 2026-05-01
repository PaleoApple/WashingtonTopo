import rasterio
from rasterio.enums import Resampling
from rasterio.merge import merge
import matplotlib.pyplot as plt
import numpy as np
import glob
import os
import plotly.graph_objects as go

# 1. Setup paths
dir_path = 'datasetsC/franklin_county_refresh24_2024/dtm/'
search_criteria = "*.tif"
q = os.path.join(dir_path, search_criteria)
file_list = glob.glob(q)

# 2. Downsample and Merge Logic
# Note: Merging 248 full-res files is heavy. 
# We open them as a collection to let rasterio handle the mosaic.
src_files_to_mosaic = []

try:
    for fp in file_list:
        src = rasterio.open(fp)
        src_files_to_mosaic.append(src)

    # Merge all files into one large mosaic
    # 'res' can be used to downsample during merge if needed, 
    # but for simplicity, we merge then downsample the result.
    mosaic, out_trans = merge(src_files_to_mosaic)
    
    # Close sources to free memory
    for src in src_files_to_mosaic:
        src.close()

    # 3. Downsample the merged result for Plotly
    upscale_factor = 0.01  # 1% of size
    new_height = int(mosaic.shape[1] * upscale_factor)
    new_width = int(mosaic.shape[2] * upscale_factor)
    
    # Resample the 1st band
    # We use basic numpy resizing here for the merged array
    from scipy.ndimage import zoom
    raster_data = zoom(mosaic[0], upscale_factor, order=1)

    # Handle NoData (assuming 0 or a specific value from the first file)
    # You might need to check src.nodata from one of the files
    raster_data = np.where(raster_data <= 0, np.nan, raster_data)

    # 4. Plotly 3D Visualization
    fig = go.Figure(data=[go.Surface(
        z=raster_data, 
        colorscale='viridis'
    )])

    fig.update_layout(
        title=f'3D DTM: Franklin County Mosaic ({len(file_list)} files)',
        scene=dict(
            yaxis=dict(autorange='reversed'),
            xaxis_title='X (Downsampled)',
            yaxis_title='Y (Downsampled)',
            zaxis_title='Elevation',
            aspectratio=dict(x=1, y=1, z=0.2) 
        ),
        margin=dict(l=0, r=0, b=0, t=40)
    )

    fig.show()

except Exception as e:
    print(f"An error occurred: {e}")
