import pandas as pd
numbers = pd.Series([10,20,30,40])

print(numbers)

student = {
    "Name":["Ram","Shyam","Rita"],
    "Age":[20,21,22],
    "Marks":[85,90,95]
}

df = pd.DataFrame(student)

print(df)
# print(df.head())
# print(df.tail())
# print(df.info())
print(df.shape)
print(df.columns)
print(df[["Name", "Marks"]])

# Add new col
df["City"] = [
    "Pune",
    "Delhi",
    "Mumbai"
]
print(df)

df.drop(
    columns=["City"],
    inplace=True
)
print(df)

# Row selection
print(df.iloc[0])

# condition
print(df[df["Marks"] > 90])

print(df["Marks"].mean())
print(df["Marks"].min())
print(df["Marks"].max())

print(df.sort_values("Marks"))
print(df.sort_values("Marks", ascending=False))