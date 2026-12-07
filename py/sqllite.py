import sqlite3
import pandas as pd
from config import data_path

def clean_data(data):
    data = data.dropna(how = 'all')
    data.info()
    data = data.fillna('未知')

if __name__ == '__main__':
    data = pd.read_excel(data_path)
    clean_data(data)