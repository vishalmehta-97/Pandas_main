import pandas as pd

print(pd.__version__)

# numpy backend
result_numpy=pd.read_csv('./Data/results.csv')

# arrow backend
result_arrow=pd.read_csv('./Data/results.csv',engine="pyarrow",dtype_backend="pyarrow")   # more recommended bcz its designed to handle string stuff it is more optimal i guess

print(result_numpy.head())
print(result_arrow.head())

print(result_numpy.info())
print(result_arrow.info())


# both are almost same nothing functionality changes
print(result_numpy["as"].str.contains("Keith"))
print(result_arrow["as"].str.contains("Keith"))