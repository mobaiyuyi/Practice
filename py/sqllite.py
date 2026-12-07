import sqlite3
import pandas as pd
from config import data_path

def clean_data(data):
    data = data.dropna(how = 'all')
    data.info()
    data = data.fillna('未知')
    data = data.astype(str) 
    return data
def etl_database(data):
    with sqlite3.connect("data.db") as conn:
        data.to_sql("zhaoping",conn,if_exists='replace',index=False)

if __name__ == '__main__':
    data_raw = pd.read_excel(data_path)
    data_clean = clean_data(data_raw)
    etl_database(data_clean)