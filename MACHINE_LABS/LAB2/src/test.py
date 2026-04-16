import numpy as np
import pandas as pd

#Q1
df=pd.read_csv('/Users/yugjain/Documents/MACHINE_LABS/LAB2/dataset/test.csv')
#Q2
print(f"Dataset shape: {df.shape}")
print(f"Total rows: {df.shape[0]}")
print(f"Total columns: {df.shape[1]}")
print()
print("Top 10 rows:")
print(df.head(10))
print()
print("Bottom 10 rows:")
print(df.tail(10))
print()
#Q3
numeric_columns = df.select_dtypes(include=[np.number]).columns
for col in numeric_columns:
    print(f"\nColumn: {col}")
    print(f"Min: {df[col].min()}")
    print(f"Max: {df[col].max()}")
    print(f"Mean: {df[col].mean():.2f}")
    print(f"Median: {df[col].median():.2f}")
    print(f"Standard Deviation: {df[col].std():.2f}")

#Q4

categorical_columns = df.select_dtypes(include=['object', 'category']).columns
for col in categorical_columns:
    print(f"\nColumn: {col}")
    print("Top 5 most frequent values:")
    top_values = df[col].value_counts().head(5)
    for value,count in top_values.items():
        print(f" '{value}': {count} times")

#Q5
rows_with_missing_values = df.isnull().any(axis=1).sum()
print(f"\n{rows_with_missing_values} rows have missing values.")

count_missing=df.isnull().sum().sum()
print(f"\n{count_missing} columns have missing values.")


#percentage of datset in missing values
total_cell=df.shape[0]*df.shape[1]
missing_percentage=(count_missing/total_cell)*100
print(f"\n{missing_percentage:.2%} of the cells are missing values.")

#display the missing values columns wise
print("\nMissing values columns:")
print(df.isnull().sum())




#Q6
#find the count of how many passenger
#(a) were chidren (age<12)


