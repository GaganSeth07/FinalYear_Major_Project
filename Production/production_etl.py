import pandas as pd
import mysql.connector
from tkinter import Tk
from tkinter.filedialog import askopenfilename

# =====================================================
# FILE PICKER
# =====================================================

Tk().withdraw()

file_path = askopenfilename(
    title="Select Production Excel File",
    filetypes=[("Excel Files", "*.xlsx *.xls")]
)

if not file_path:
    print("❌ No file selected!")
    exit()

print(f"📂 Selected File: {file_path}")

# =====================================================
# LOAD EXCEL
# =====================================================

df = pd.read_excel(file_path)

# =====================================================
# RENAME COLUMNS
# =====================================================

df.columns = [
    "DATE",
    "MACHINE NAME",
    "ITEM NAME",
    "ITEM WEIGHT",
    "TOTAL HRS",
    "HRS OF OPERATION",
    "DOWNTIME HRS",
    "DOWNTIME REASON",
    "DOWNTIME REASON TYPE",
    "STD CYCLE TIME",
    "ACTUAL CYCLE TIME",
    "MAX QTY",
    "CAL QTY",
    "OK QTY",
    "REJ QTY ON",
    "REJ QTY OFF",
    "TOTAL QTY",
    "TOTAL RAW INPUT",
    "RAW HDPE001",
    "RAW HDPE002",
    "RAW GRINDING",
    "RAW CONSUMED",
    "RAW REJECTED ON",
    "RAW REJECTED OFF",
    "AVAILABILITY PERCENT",
    "PERFORMANCE EFFICIENCY PERCENT",
    "QUALITY PRODUCED PERCENT",
    "OEE PERCENT"
]

# =====================================================
# DATE CONVERSION
# =====================================================

df["DATE"] = pd.to_datetime(
    df["DATE"],
    dayfirst=True
).dt.date

# =====================================================
# MYSQL CONNECTION
# =====================================================

conn = mysql.connector.connect(
    host="localhost",
    user="root",
    password="database",
    database="production_db"
)

cursor = conn.cursor()

# =====================================================
# CLEAR OLD DATA
# =====================================================

cursor.execute("TRUNCATE TABLE production_data")

print("🗑️ Old Production data deleted successfully!")

# =====================================================
# INSERT QUERY
# =====================================================

query = """
INSERT INTO production_data (

    `DATE`,
    `MACHINE NAME`,
    `ITEM NAME`,
    `ITEM WEIGHT`,
    `TOTAL HRS`,
    `HRS OF OPERATION`,
    `DOWNTIME HRS`,
    `DOWNTIME REASON`,
    `DOWNTIME REASON TYPE`,
    `STD CYCLE TIME`,
    `ACTUAL CYCLE TIME`,
    `MAX QTY`,
    `CAL QTY`,
    `OK QTY`,
    `REJ QTY ON`,
    `REJ QTY OFF`,
    `TOTAL QTY`,
    `TOTAL RAW INPUT`,
    `RAW HDPE001`,
    `RAW HDPE002`,
    `RAW GRINDING`,
    `RAW CONSUMED`,
    `RAW REJECTED ON`,
    `RAW REJECTED OFF`,
    `AVAILABILITY PERCENT`,
    `PERFORMANCE EFFICIENCY PERCENT`,
    `QUALITY PRODUCED PERCENT`,
    `OEE PERCENT`

)

VALUES (

    %s,%s,%s,%s,%s,%s,%s,%s,%s,%s,
    %s,%s,%s,%s,%s,%s,%s,%s,%s,%s,
    %s,%s,%s,%s,%s,%s,%s,%s

)
"""

# =====================================================
# INSERT DATA
# =====================================================

data = [tuple(row) for row in df.values]

cursor.executemany(query, data)

conn.commit()

print(f"✅ {cursor.rowcount} rows inserted successfully!")

# =====================================================
# CLOSE CONNECTION
# =====================================================

cursor.close()
conn.close()

print("🚀 Production ETL completed successfully!")