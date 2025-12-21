import pandas as pd


coffee=pd.read_csv('./WarmupData/coffee.csv')
print(coffee)

# In the dataset we dont have any null values so first we'll make the null values in the dataframe

coffee.loc[1:3,"Units Sold"]=pd.NA
print(coffee)
print(coffee.info())


# WITH THIS WE CAN ADD THE MEAN VALUE OF THE TABLE IN THE Nan VALUE
print(coffee.fillna(coffee["Units Sold"].mean()))
print(coffee.fillna(30)) # can just also do this

print(coffee.head())

#USING Interpolate ( this helps to fill the NAN by giving the related value according to its neighbor value)

coffee["Units Sold"]=coffee["Units Sold"].interpolate()
print(coffee.head())

## again we trying to do this with some other method
coffee.loc[3:5,"Units Sold"]=pd.NA
print(coffee)

# with this we can just drop the NAN value row from the DATAFRAME
coffee=coffee.dropna()
print(coffee)

## this will help when there are many NAN values in the different diff column and you want to remove the row only where the Units Sold has NAN Values (otherwise if we use just dropna() it will remove all the rows which contain NAN values)
print(coffee.dropna(subset=["Units Sold"])) 



# again we are filling some NAN values
coffee.loc[6:8,"Units Sold"]=pd.NA
print(coffee)   

## now we if we want to access the data(row) which contain NAN values we can do this
print(coffee[coffee["Units Sold"].isna()])

## and if want to access ony the values which dont have null values
print(coffee[coffee["Units Sold"].notna()])

