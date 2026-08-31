from load_data import load_data

df = load_data()

print("Columns:")
for i, column in enumerate(df.columns, start=1):
    print(i, ":", column)

print("\nData types:")
print(df.dtypes)