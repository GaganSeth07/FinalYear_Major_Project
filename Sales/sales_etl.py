import pandas as pd
import mysql.connector
from tkinter import Tk
from tkinter.filedialog import askopenfilename

# 🔹 HIDE TKINTER ROOT WINDOW
Tk().withdraw()

# 🔹 OPEN FILE PICKER
file_path = askopenfilename(
    title="Select Sales Excel File",
    filetypes=[("Excel Files", "*.xlsx *.xls")]
)

# 🔹 CHECK IF FILE SELECTED
if not file_path:
    print("❌ No file selected!")
    exit()

print(f"📂 Selected File: {file_path}")

# 🔹 LOAD EXCEL FILE
df = pd.read_excel(file_path)

# 🔹 RENAME COLUMNS
df.columns = [
    "Customer Code",
    "DATE SHIPPED",
    "Customer Name",
    "Customer City",
    "State Code",
    "State",
    "Zone",
    "Material Group",
    "TareWeight (per unit)",
    "Apprx. Cost per kg.",
    "Total Cost per piece (CP)",
    "Billed Quantity",
    "Master Weight (overall)",
    "Price per piece (SP)",
    "Margin per piece (Profit)"
]

# 🔹 DATE CONVERSION
df["DATE SHIPPED"] = pd.to_datetime(
    df["DATE SHIPPED"],
    dayfirst=True
).dt.date

# 🔹 REMOVE COMMAS FROM NUMBERS
numeric_cols = [
    "Total Cost per piece (CP)",
    "Master Weight (overall)"
]

for col in numeric_cols:
    df[col] = (
        df[col]
        .astype(str)
        .str.replace(",", "")
        .astype(float)
    )

# 🔹 MYSQL CONNECTION
conn = mysql.connector.connect(
    host="localhost",
    user="root",
    password="database",
    database="sales_db"
)

cursor = conn.cursor()

# 🔥 STEP 1 — CLEAR OLD DATA
cursor.execute("TRUNCATE TABLE sales_data")

print("🗑️ Old data deleted successfully!")

# 🔹 INSERT QUERY
query = """
INSERT INTO sales_data (

    `Customer Code`,
    `DATE SHIPPED`,
    `Customer Name`,
    `Customer City`,
    `State Code`,
    `State`,
    `Zone`,
    `Material Group`,
    `TareWeight (per unit)`,
    `Apprx. Cost per kg.`,
    `Total Cost per piece (CP)`,
    `Billed Quantity`,
    `Master Weight (overall)`,
    `Price per piece (SP)`,
    `Margin per piece (Profit)`

)

VALUES (

    %s, %s, %s, %s, %s,
    %s, %s, %s, %s, %s,
    %s, %s, %s, %s, %s

)
"""

# 🔹 DATAFRAME → TUPLES
data = [tuple(row) for row in df.values]

# 🔹 INSERT DATA
cursor.executemany(query, data)

# 🔹 SAVE CHANGES
conn.commit()

print(f"✅ {cursor.rowcount} rows inserted successfully!")

# 🔹 CLOSE CONNECTION
cursor.close()
conn.close()

print("🚀 Sales ETL completed successfully!")