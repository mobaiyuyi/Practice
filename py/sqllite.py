import sqlite3
import pandas as pd
from config import data_path

data = pd.read_excel(data_path)

print(data.head(5))