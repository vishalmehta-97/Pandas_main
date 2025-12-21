import pandas as pd

df=pd.DataFrame([[1,2,3],[4,5,6],[7,8,9],[10,11,12]],columns=["A","B","C"],index=["x","y","z","zz"])

print(df.head())     # WITH THIS WE CAN SEE THE FIRST FIVE ROWS OF THE DATAFRAME


# WITH THIS WE CAN SPECIFY HOW MUCH ROWS WE WANT TO SEE
print(df.head(1)) 
print(df.head(2)) 
print(df.head(3))

print()

print(df.tail())  # AND WITH THIS WE CAN SEE THE ROWS FROM THE BOTTOM OF THE DATAFRAMe


# SPECIFIYING HOW MANY ROWS WE WANT TO SEE FROM THE BOTTOM
print(df.tail(1))


'''MORE USEFULL FUNCTIONS'''
print()
print(df.columns)     # This will show all the column name of the data frame

print(df.index)       # This will show the indexes of the data frame
print(df.index.tolist())

''' TO GET THE INFO ABOUT THE DATAFRAME'''
   

print(df.info())    # TO GET INFO

print(df.describe())   # THIS WILL GIVE THE DESCRIPTION OF THE DATAFRAME

print(df)

print(df.nunique())   # THIS WILL SHOW THE NO OF UNIQUE VALUES IN EACH COLUMN IN THE DATAFRAME
print(df["A"].unique())   # THIS WILL SHOW THE NO OF UNIQUE VALUES IN SPECIFIC COLUMN IN THE DATAFRAME (eg "A" In the example)


print(df.shape)   #  This will show the Shape(Dimension) of the DF
print(df.size)    # This will show the total No. of items