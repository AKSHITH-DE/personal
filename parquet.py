# # Writing mode
import pandas as pd

df = pd.DataFrame({
    "Name": ["Alice", "Bob", "Charlie"],
    "Role": ["Engineer", "Designer", "Manager"],
    "Salary": [95000, 82000, 10005000]
})

# Saves as a compressed binary Parquet file (overwrites if it exists)
df.to_parquet(r"C:\Users\MAHIPATHI\Downloads\employees.parquet", engine="pyarrow", index=False)

# # # Reading mode
# import pandas as pd

# # 1. Read the entire file
# df_all = pd.read_parquet(r"C:\Users\MAHIPATHI\Downloads\employees.parquet", engine="pyarrow")
# print(df_all)

# # 2. Read ONLY specific columns (skips reading the 'Role' column entirely)
# df_salaries = pd.read_parquet(
#     r"C:\Users\MAHIPATHI\Downloads\employees.parquet",
#     columns=["Name", "Salary"],
#     engine="pyarrow"
# )
# print(df_salaries)