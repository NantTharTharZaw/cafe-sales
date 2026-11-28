import pandas as pd
from pathlib import Path

df = pd.read_csv("dirty_cafe_sales.csv")

print(df.head)
print(df.head(10))
print(df.shape)
print(df.columns.tolist())
print(df.info)
print(df.isna())
print(Path(__file__).resolve().parent)
print(__file__)


BASE_DIR = Path(__file__).resolve().parent
INPUT_FILE = BASE_DIR / "dirty_cafe_sales.csv"
 
print(INPUT_FILE) 

COLUMNS = {
    "Transaction ID": "transaction_id",
    "Item": "item",
    "Quantity": "quantity",
    "Price Per Unit": "price_per_unit",
    "Total Spent": "total_spent",
    "Payment Method": "payment_method",
    "Location": "location",
    "Transaction Date": "transaction_date",
}
df = df.rename(columns=COLUMNS)

def prepare_sales(df:pd.DataFrame):
    print[list(COLUMNS)].rename(columns=COLUMNS)
    print(df)
    
    
def clean_sales():
   df = pd.read_csv("dirty_cafe_sales.csv",dtype="string", keep_default_na=False)
   prepare_sales(df)

BASE_DIR = Path(__file__).resolve().parent
INPUT_FILE = BASE_DIR / "dirty_cafe_sales.csv"