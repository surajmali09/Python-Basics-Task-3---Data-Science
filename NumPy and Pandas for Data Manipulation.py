# Task 3: NumPy and Pandas for Data Manipulation

import numpy as np
import pandas as pd


arr = np.array([10, 20, 30, 40, 50])
print("Original Array:", arr)


print("Array + 5:", arr + 5)
print("Array * 2:", arr * 2)


matrix = np.array([[1, 2, 3], [4, 5, 6]])
print("\nMatrix:\n", matrix)
print("Matrix + arr[:3]:\n", matrix + arr[:3])


data = {
    "Name": ["Alice", "Bob", "Charlie", "David", "Eva"],
    "Age": [25, 30, np.nan, 40, 35],
    "Salary": [50000, 60000, 55000, np.nan, 65000]
}
df = pd.DataFrame(data)

print("\nOriginal DataFrame:\n", df)


df_cleaned = df.dropna()  
print("\nDataFrame after removing missing values:\n", df_cleaned)


df_filled = df.fillna({"Age": df["Age"].mean(), "Salary": df["Salary"].mean()})
print("\nDataFrame after filling missing values:\n", df_filled)


avg_salary = df_filled["Salary"].mean()
print("\nAverage Salary:", avg_salary)


df_group = df_filled.groupby("Age")["Salary"].mean()
print("\nAverage Salary by Age:\n", df_group)

df_filled.to_csv("cleaned_dataset.csv", index=False)
print("\nCleaned dataset saved as 'cleaned_dataset.csv'")
