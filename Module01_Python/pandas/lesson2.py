import pandas as pd
numbers = pd.Series([10,20,30,40])

df = pd.read_csv(
    "C:\Projects\Conda\Module01_Python\pandas\student.csv"
)


# df.to_csv(
#     "new_students.csv",
#     index=False
# )

# df.isnull().sum()

# df.dropna()

# df.fillna(0)

df["Salary"] = [
    100,101,102,103,104
]
print(df.head())
# Avg age
print(df["Salary"].mean())
print(df["Salary"].max())
print(df["Salary"].min())

print(df[df["Salary"] > 101])

print(df.sort_values("Salary", ascending=False))

df.to_csv('student_output.csv', index=False)


df1 = pd.read_csv(
    "C:\Projects\Conda\student_output.csv"
)

print(df1[:4])
