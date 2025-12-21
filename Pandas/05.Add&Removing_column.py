import pandas as pd


coffee=pd.read_csv('./WarmupData/coffee.csv')

print(coffee.head())

print(coffee.loc[0:3,"Coffee Type"])
print(coffee[(coffee["Day"]=="Monday")])


## ADDING A NEW COLUMN "Price"
coffee["Price"]=4.99 

print(coffee.head())

## Now we want to specificly give the price to espresso and latte
import numpy as np

coffee["New Price"]=np.where(coffee["Coffee Type"]=="Espresso",3.99,5.99)
print(coffee)  

## This will remove the Index 0th Row just for the instance(or we can say just for this line of code from the next line it will not work)
print(coffee.drop(0))

## Now we want to remove the old Price Column Which Contain Same Values for both the coffee
print(coffee.drop(columns=["Price"]))  # but this will also happen for just the instance
print (coffee.head())

#To Remove it permenantly we can do this
# print(coffee.drop(columns=["Price"],inplace=True))
# print(coffee)

'''Or simply we can do is that'''    ## this one is more proffesional
coffee=coffee.drop(columns=["Price"])
print(coffee)  

print("\n\n\n")

# ## NOW ADDING ONE MORE ROW "REVENUE" WHICH IS THE PRODOUCT OF UNITS SOLDS AND NEW_PRICE
print(coffee.columns)

coffee['Revenue']= coffee["Units Sold"] * coffee["New Price"]
print(coffee.head())


## Rename the column name New Price to Price

coffee=coffee.rename(columns={"New Price": "Price"})
print(coffee.head())

