Convert the code from part 1 into a Python toolbox.
1. Use the four parameters from part 1. Don't forget to add the fourth parameter to the params list that gets returned from `getParameterInfo()`. Here are the parameter data types:
    1. GPRasterLayer (make sure you set the correct direction)
    2. DEFile (make sure you set the correct direction)
        1. To force the user to select a .png file, add a filter after you create the parameter, like this (assuming your parameter is called param2):
            `param2.filter.list = ['png']`
        2. This code will still be inside the `getParameterInfo()` method, but after you create param2 (or whatever you call it) and before you return the list of parameters from the method.
    3. GPLong
2. Copy the code from part 1, steps 2-4, and put it in the execute method for the tool. Change the code that gets the parameters so it uses `parameters[n].valueAsText` or `parameters[n].value` (whichever is appropriate) instead of having values provided.
3. Put the import statement for `matplotlib` at the beginning of the script.
4. Run the tool with a cutoff value of 200.
