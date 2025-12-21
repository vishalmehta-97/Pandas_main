import pandas as pd

bio=pd.read_csv('./Data/bios.csv')
print(bio.head())

print(bio.info())

'''Filtering'''

print(bio.loc[bio["height_cm"]>210,["name","height_cm"]])
# WE CAN ALSO DO THIS (SHORTHAND)
print(bio[bio["height_cm"]>210])


# FOR THE MULTIPLE CONDITION 
print(bio[(bio["height_cm"]>210) & (bio["born_country"]=="USA")])


## Specific condition based on string operations
print(bio[bio["name"].str.contains("Keith")])
print(bio[bio["name"].str.contains("keith",case=False)])  # if want to remove the case sensitiveness form the name we can do this
# Regex Syntax (|=or)
print(bio[bio["name"].str.contains("keith|patrick",case=False)])


## more
print(bio[bio["born_country"].isin(["USA","FRA","GBR"]) & (bio["name"].str.startswith("Keith"))])

## USING QUERY FUNCTION ( WE CAN ALSO DO FILTER USING THIS FUNC )

print(bio.query('born_country=="USA" and born_city=="Seattle"'))

 