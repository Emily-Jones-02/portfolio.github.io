Step 1 - 
Create a new notebook in the Week_8\problem1 folder.
Import the two modules that you need:
import `matplotlib.pyplot` as `plt`
import `arcpy`
Check out the Spatial Analyst extension.

Step 2 - 
Create a variable at the top of your script (after the import statements) for each of the four parameters listed above and set them equal to these values. You can call the variables whatever you want, although the names need to be descriptive.

Elevation raster: The full path to `data\cach_ned10_clip_int.img`
Flow accumulation raster: The full path to a new output file for a flow accumulation raster (.tif or .img)
Flow accumulation plot: The full path to a new output file for a flow accumulation plot (.png)
Cutoff: 1000

Make sure you use full paths. Do not set the workspace! (You're going to turn this into a tool, and you don't want to set the workspace in a tool because then your tool would only work in that folder. That would be lame, not to mention fairly useless.)

Step 3 - 
Remember that there are examples in the raster-geoprocessing notebook to do all of these steps (the notebook used filenames, but you need to use variables). Add code that:
1. Runs the `FlowDirection()` tool on the elevation raster (parameter 1) and stores the output in a variable.
2. Runs the `FlowAccumulation()` tool on the flow direction output and stores the output in a variable.
3. Saves the output from the flow accumulation tool using the filename specified with your flow accumulation raster parameter (parameter 2).
4. Test your code and then open the output in ArcGIS to make sure it looks like accumulation.tif from the example in last week's notebook.

Step 4 - 
Reclassify your flow accumulation raster so that pixels with values above the cutoff parameter are set to 1 and the ones below the cutoff parameter are set to 0.

Old value	New value
> cutoff	1
< cutoff	0

Add more code to your script that:
1. Reclassifies the flow accumulation raster as requested.
2. Uses `RasterToNumPyArray()` to create a numpy array containing the result from the previous step.
3. Calls imsave to save the numpy array to an image with the filename specified by the parameter 3, using a gray color map. Use this code, but replace filename and data with the correct values, where data is the numpy array that you want to plot:
`plt.imsave(filename, data, cmap='gray_r')`
