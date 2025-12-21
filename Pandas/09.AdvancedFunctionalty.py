import pandas as pd
import numpy as np

'''shift(),rank(),rolling(),cumsum()'''

coffee=pd.read_csv('./WarmupData/coffee.csv')
bio=pd.read_csv('./Data/bios.csv')


## Making Some needed columns

coffee["Price"]=np.where(coffee["Coffee Type"]=="Espresso",3.99,5.99)
print(coffee)  

coffee["Revenue"]=coffee["Price"]*coffee["Units Sold"]
print(coffee)


''' .SHIFT()'''  # this will help in to do comparison to the before data( in this example we are comparing the Renveue of one day to another day)

coffee["yesterday_revenue"]=coffee["Revenue"].shift(1)
coffee["yesterday_revenue"]=coffee["Revenue"].shift(2)
# coffee["yesterday_revenue"]=coffee["Revenue"].shift(-2)  ## we can also check the back sifts aswell
print(coffee)

coffee["percent_change"]=coffee["Revenue"]*100/coffee["yesterday_revenue"]

print(coffee)


'''BIO DATASET'''

''' Rank Function '''

print(bio.head)
bio["height_rank"]=bio["height_cm"].rank(ascending=False)
print(bio.sort_values(["height_rank"]).sample(10)[["name","height_rank"]])
 

''' Cumsum() '''  # it will show your total revenue over time

coffee["cumulative_revenue"]=coffee["Revenue"].cumsum()
print(coffee.loc[:,["Revenue","cumulative_revenue"]])

'''Rolling Function (Coffee Dataset)'''

latte=coffee[coffee["Coffee Type"]=="Latte"].copy()
print(latte[["Coffee Type","Revenue"]])

latte["3_day"]=latte["Units Sold"].rolling(3).sum()
print(latte[["Coffee Type","Units Sold","3_day","Revenue"]])   # it will show the Units Sold in 3 days using rolling and we can also use this in Revenue
