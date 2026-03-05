import pandas as pd

# Load dataset
df = pd.read_csv("synthetic_dataset.csv")

print("Original Shape:", df.shape)

# Handling Missing Values

# Fill numeric missing values with mean
numeric_cols = df.select_dtypes(include='number').columns
df[numeric_cols] = df[numeric_cols].fillna(df[numeric_cols].mean())

# Fill categorical missing values with mode
categorical_cols = df.select_dtypes(include='object').columns
for col in categorical_cols:
    df[col].fillna(df[col].mode()[0], inplace=True)


# Removing Duplicates
df.drop_duplicates(inplace=True)


#  Standardizing Text Columns

for col in categorical_cols:
    df[col] = df[col].str.strip().str.lower()

print("Cleaned Shape:", df.shape)


# Final Check

print("\nMissing Values After Cleaning:")
print(df.isnull().sum())