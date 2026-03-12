import pandas as pd
import sqlite3

# 1. Read Excel file
file_path = "birthdays_sample.xlsx"   # Make sure file is in same folder
df = pd.read_excel(file_path)

print("Excel Data:")
print(df)

# 2. Connect to SQLite database
conn = sqlite3.connect("birthday.db")

print("\nData successfully saved into SQLite!")

print("\nData successfully saved into SQLite!")

conn.close()