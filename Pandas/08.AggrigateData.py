import pandas as pd

bio=pd.read_csv('./Data/bios.csv')
print(bio.head())

'''Combine things , Group Things , Use Pivot Tables etc.'''

## VALUE_COUNT
print(bio["born_city"].value_counts())   # This will show the counts of athletes from the cities


## NOW We have combined things that No. of the Athletes form different region From USA
print(bio[bio["born_country"]=="USA"]["born_region"].value_counts().head())
print(bio[bio["born_country"]=="IND"]["born_region"].value_counts().head())

## Just trying
# print(bio[bio["born_country"]=="USA"]["died_date"].isna())


'''USING GROUP BY'''


# print(bio.groupby(["born_country"])["height_cm"]>180)  ## still trying have to check in the Chatgpt

coffee=pd.read_csv('./WarmupData/coffee.csv')
print(coffee)

print()

# Here We GROUPED COFFEE TYPE and also to get its total no of units sold
print(coffee.groupby(["Coffee Type"])["Units Sold"].sum())

# Here we are getting the avg 
print(coffee.groupby(["Coffee Type"])["Units Sold"].mean())

import numpy as np
coffee["Price"]=np.where(coffee["Coffee Type"]=="Espresso",3.99,5.99)
print(coffee)  ## Price Column Added

coffee['Revenue']= coffee["Units Sold"] * coffee["Price"]
print(coffee.head())


# SOME MORE USEFUL THINGS WE CAN DO

print(coffee.groupby(["Coffee Type"]).agg({"Units Sold":"sum","Price":"mean"}))
print(coffee.groupby(["Coffee Type","Day"]).agg({"Units Sold":"sum","Price":"mean"}))


''' PIVOT TABLE (VERY USEFUL FOR LONGER TERM TO GET INSIGHTS AND RELATION)'''

pivot = coffee.pivot(columns="Coffee Type",index="Day",values="Revenue")
print(pivot)
print(pivot.sum())
print(pivot.sum(axis=1))



### NOW ALL THIS WITH THE BIO DATASET

bio["born_date"]=pd.to_datetime(bio["born_date"])
print(bio.groupby(bio["born_date"].dt.year)["name"].count().reset_index().sort_values("name",ascending=False))

# More in that
bio["month_born"]=bio["born_date"].dt.month
bio["year_born"]=bio["born_date"].dt.year
print(bio.groupby([bio["month_born"],bio["year_born"]])["name"].count().reset_index().sort_values("name",ascending=False))
