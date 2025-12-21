import pandas as pd


coffee=pd.read_csv('./WarmupData/coffee.csv')

print(coffee.head())

'''TO GET/ACCESS THE VALUES OR SPECIFIC VALUES'''
 
''' "loc"= it allows us to filter by rows & columns in the dataframe'''
##{coffee.loc[Rows,Columns]}

print(coffee.loc[0])
print(coffee.loc[[0,1,2,5]])
print(coffee.loc[0:])
print(coffee.loc[5:8])
print("HIIII")
print(coffee.loc[5:8,"Day"])
print(coffee.loc[5:8,["Day","Units Sold"]])
print(coffee.loc[[1,3,5,7,9],"Day"])


''' "iloc"= Instead of giving the names to the columns with this we just simply give the index no '''

print(coffee.iloc[5:8,[0,2]])
print(coffee.iloc[5:8,0:2])

## NOTE: THEY BOTH (loc & iloc) ARE ALMOST SAME BUT IN iloc THE UPPER INDEX IS NOT INCLUSIVE, WHERE WITH .loc IT WAS INCLUSIVE



# ONE MORE THING WE CAN DO IS THIS
# coffee.index=coffee["Day"]
# print(coffee.head())
# print(coffee) 

# print(coffee.loc[["Monday","Tuesday"],["Day","Units Sold"]])


'''TO DO CHANGES/MODIFICATION/ALTERATION IN THE DATA '''
print(coffee)

coffee.loc[1:3,"Units Sold"]=10
print(coffee)
# after this value has be change to 10 from 15(previous values)

coffee.iloc[4:7,2]=10
print(coffee)         # this is by usinf iloc


'''THIS THING ALSO DO THE SAME THING'''
coffee.at[4:7,"Units Sold"]=23
print(coffee)

coffee.iat[5,2]=27  #THIS .iat ONLY WORKS FOR THE SPECIFIC VALUE IT DOES WORK ON SLICING
print(coffee)

# NOTE: NORMALLY WE USE .loc and .iloc 


'''Some Other Ways To Access Data'''

print(coffee["Day"])


## SORTING

print(coffee.sort_values("Units Sold")) # Ascending Order
print(coffee.sort_values("Units Sold",ascending=False))  # For Decending Order
print(coffee.sort_values(["Units Sold","Coffee Type"],ascending=False))
print(coffee.sort_values(["Units Sold","Coffee Type"],ascending=[0,1]))  #[False(decending),True(ascending)]


#  ITERATION   (not recommended for lot of use cases but there are times that you just need to iterate through row by row in your data frame)


# print(coffee)
# for index , row in coffee.iterrows():
#     print(index)
#     print(row["Units Sold"])
#     print("\n\n\n\n")