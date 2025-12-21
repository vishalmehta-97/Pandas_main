import pandas as pd

data = {
    'Name': ['Pavan', 'Kapil', 'Lalit', 'Ishan', 'Om'],
    'Age': [25, None, 44, 23, None],
    'Salary': [50000, 60000, 70000, None, None]
}

df=pd.DataFrame(data)
print(df)

print(df.isnull().mean()*100)