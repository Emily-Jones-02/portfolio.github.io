# Import modules
import matplotlib.pyplot as plt
import arcpy

# Check out Spatial Analyst extension
arcpy.CheckOutExtension('spatial')

# Create a variable for each parameter.
elevation_raster = arcpy.GetParameterAsText(0) # First parameter
flow_acc_raster = arcpy.GetParameterAsText(1) # Second parameter
flow_acc_plot = arcpy.GetParameterAsText(2) # Third parameter
cutoff = arcpy.GetParameter(3) # Fourth parameter

# Run the FlowDirection tool on the first parameter and
# store the output as a variable.
flow_dir = arcpy.sa.FlowDirection(elevation_raster)

# Run the FlowAccumulation tool on the FlowDirection tool's 
# output and store the output as a variable.
flow_acc = arcpy.sa.FlowAccumulation(flow_dir)

# Save the output from the FlowAccumulation tool using the 
# filename specified by the second parameter.
flow_acc.save(flow_acc_raster)

# Reclassify: Put a 1 where the accumulation raster is greater 
# than the cutoff and a 0 everywhere else.
binary_accumulation = arcpy.sa.GreaterThan(flow_acc, cutoff)

# Create a numpy array containing the result from the previous step
plot_array = arcpy.RasterToNumPyArray(binary_accumulation)

# Save the numpy array to an image with the filename specified
# by the third parameter
plt.imsave(flow_acc_plot, plot_array, cmap='gray_r')

# Send a 'Done' message
arcpy.AddMessage('Done!')


