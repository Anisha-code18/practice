import pandas as pd

data = {
    'Name': ['Alice', 'Bob', 'Charlie', 'David', 'Eve'],
    'Age': ['25', '30', None, '22', '28'],
    'Gender': ['Female', 'Male', 'Male', 'Male', 'Female'],
    'Department': ['HR', 'IT', 'IT', 'Finance', 'HR'],
    'Joining_Date': ['2020-01-15', '2019-07-01', '2021-02-28', '2020-11-11', '2022-05-20']
}

df = pd.DataFrame(data)
print("DATAFRAME:")
print(df)
print("CONVERTING AGE TO NUMERIC TYPE:")
print(pd.to_numeric(df['Age']))
print("CONVERTING GENDER TO CATEGORY :")
df['Gender']=df['Gender'].astype('category')
print(df['Gender'])
print("DATATYPES OF COLUMNS:")
print(df.dtypes)
print("CONCISE SUMMARY:")
print(df.info())
print("COLUMNS INCLUDING OBJECT : ")
print(df.select_dtypes('object'))
print("COUNT OF MISSING VALUES:")
print(df.isnull().sum())
print("UNIQUE VALUES OF DEPARTMENT COLUMN:")
print(df['Department'].unique())
print("CLEANING THE COLUMN:")
df=df.columns.str.strip().str.lower().str.replace('','_')
print(df)
