import pandas as pd

coffee=pd.read_csv('https://raw.githubusercontent.com/KeithGalli/complete-pandas-tutorial/refs/heads/master/warmup-data/coffee.csv')
print(coffee)   # Alternative way to read the csv from Github

## TO IMPORT PARQUET FILE
result=pd.read_parquet('./Data/results.parquet')
print(result.head())


## TO IMPORT EXCEL FILE
olympics_data=pd.read_excel('./data/olympics-data.xlsx',sheet_name="results")

print(olympics_data.head())

## TO READD CSV FILE
bio=pd.read_csv('./Data/bios.csv')
print(bio.head())

#CHANGING TO PARQUET
print(bio.to_parquet) 




#####
'''WARMUP DATA'''

coffee=pd.read_csv('./WarmupData/coffee.csv')

print(coffee.head())
print(coffee.info())

print(coffee.sample(10)) # This is usefull when the data is scattered and you just only want to sense the data to know that what kind of data is this means this will show the random rows every time
print(coffee.sample(10,random_state=1))   
'''and the random_state will ensure that even after running this multiple times this will not change to the different states'''


