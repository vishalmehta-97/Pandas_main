import pandas as pd

coffee=pd.read_csv('./WarmupData/coffee.csv')

print(coffee.head())

print(coffee.loc[0:3,"Coffee Type"])
print(coffee[(coffee["Day"]=="Monday")])


''' JUST TRYING NEW THINGS IF WE DO COFFEE_NEW=COFFEE , BOTH WILL GET THE SAME DATA VALUES AFTER ALTERING ANY ONE OF THEM SO INSTEAD OF DOING THIS WE DO THIS SO THAT IF DO SOME CHANGE IN THE NEW_COFFEE IT DOESNT EFFECT THE COFFEE'''
coffee_new=coffee.copy() 

## ADDING A NEW COLUMN "Price"
price_col=coffee_new["Price"]=4.99 

print(coffee.head())

## Now we want to specificly give the price to espresso and latte
import numpy as np

coffee_new["New Price"]=np.where(coffee["Coffee Type"]=="Espresso",3.99,5.99)
print(coffee_new)  

## This will remove the Index 0th Row just for the instance(or we can say just for this line of code from the next line it will not work)
print(coffee_new.drop(0))

## Now we want to remove the old Price Column Which Contain Same Values for both the coffee
print(coffee_new.drop(columns=["Price"]))  # but this will also happen for just the instance
print (coffee_new.head())

#To Remove it permenantly we can do this
print(coffee_new.drop(columns=["Price"],inplace=True))

print(coffee_new)
print(coffee)

