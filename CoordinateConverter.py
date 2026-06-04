#Coordinate Converter
#This file contains functions that convert coordinates between coordinate reference systems 
import pandas as pd 
import pyproj

def BulkCoordinateConverter(CoordinateTable, Xcoordinate, Ycoordinate, OrigionalCRS, NewCRS, OutputCSV=False): 
    """
    Parameters
    ----------
    CoorinateTable : The csv file containing coordinate to be converted 
    Xcoordinate : The name of the column within the CoordinateTable containing the x coordinates 
    Ycoordinate : The name of the column within the CoordinateTable containing the y coordinates 
    OrigionalCRS : The Coordinate Reference System the origional coordinates are recorded in (i.e. 'EPSG:27700')
    NewCRS : The Coordinate Reference System to convert origional coordinates into (i.e. 'EPSG:4326')
    OutputCSV : The filepath to save the new CRS coordinates as a csv file 

    Returns
    -------
    NewCoordinateTable : A pandas dataframe containing the old and new CRS coordinates. This dataframe is exported as a csv file if OutputCSV is used. 
    
    Method 
    -------
    This function uses the python package pyproj to complete the coordinate conversion. 
    """
    CoordinateTableDF = pd.read_csv(CoordinateTable)
    
    print(CoordinateTableDF)

    Origional_X = CoordinateTableDF[Xcoordinate]
    Origional_Y = CoordinateTableDF[Ycoordinate]

    Origional_X.to_list()
    Origional_Y.to_list()

    #Set up the coordinate converter and execute 
    Origional_CRS = pyproj.Proj(init=OrigionalCRS) #CRS the data is currently in 
    New_CRS = pyproj.Proj(init=NewCRS) #CRS the data is to be converted to 

    length = len(Origional_X)
    print(f'Total number of records: {length}')

    New_X = [] 
    New_Y = [] 
    n=0 
    while n < length: 
        Coor_X = Origional_X[n]
        Coor_Y = Origional_Y[n]

        X, Y = pyproj.transform(Origional_CRS, New_CRS, Coor_X, Coor_Y)
        print(X, Y) 

        New_X.append(X)
        New_Y.append(Y)

        n = n+1 

    #Add the Eastings and Northings to the datatable 
    CoordinateTableDF['New_X_Coordinate'] = New_X
    CoordinateTableDF['New_Y_Coordinate'] = New_Y

    print(CoordinateTableDF)

    #Export the table to csv 
    if OutputCSV == False: 
        pass
    else: 
        CoordinateTableDF.to_csv(OutputCSV)
        print('Exported to csv')
    
    return(CoordinateTableDF)
    