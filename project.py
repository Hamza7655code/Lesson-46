import pandas as pd

data = {
    "Student Name": ["Ahmad", "John", "David", "Bob", "Fill"],
    "Maths": [78, None, 88, 62, 39],
    "Science": [85, 55, None, 58, 42],
    "English": [72, 60, 84, None, 35]
}

df = pd.DataFrame(data)

print("First rows using head():")
print(df.head())

print("\nLast rows using tail():")
print(df.tail())

print("\nInfo about DataFrame:")
df.info()

print("\nFill missing values using fillna():")
df_filled = df.fillna(50)
print(df_filled)

print("\nDrop rows with missing values using dropna():")
df_dropped = df.dropna()
print(df_dropped)
