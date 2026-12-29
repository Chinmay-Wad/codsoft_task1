import numpy as np
import pandas as pd

df = pd.read_csv("dirty_cafe_sales.csv")

print(df.shape)
print(df.head())
print(df.info())
print(df.describe(include="all"))
print(df.isnull().sum())
print(df.duplicated().sum())

cleaned_df = df.copy()
cleaned_df.columns = cleaned_df.columns.str.strip().str.lower().str.replace(r"[^\w]+", "_", regex=True)
cleaned_df = cleaned_df.drop_duplicates().reset_index(drop=True)

placeholders = ["", "na", "n/a", "null", "none", "nan", "-", "?", "error", "unknown"]

for col in cleaned_df.select_dtypes(include=["object", "string"]):
    s = cleaned_df[col].astype(str).str.strip()
    cleaned_df[col] = s.where(~s.str.lower().isin(placeholders), np.nan)

for col in cleaned_df.select_dtypes(include=[np.number]):
    cleaned_df[col] = cleaned_df[col].fillna(cleaned_df[col].median())

for col in cleaned_df.select_dtypes(include=["object", "string"]):
    mode = cleaned_df[col].mode()
    cleaned_df[col] = cleaned_df[col].fillna(mode[0] if not mode.empty else "Unknown")

print(cleaned_df.isnull().sum().sum())
print(cleaned_df.dtypes)
print(cleaned_df.shape)
print(cleaned_df.head())