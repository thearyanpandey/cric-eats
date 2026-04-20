import sqlite3
import pandas as pd

print('Exporting data for Power BI....')

#conn
conn = sqlite3.connect('criceats.db')

#read tables into pandas df1
orders_df = pd.read_sql_query("SELECT * FROM orders", conn)
matches_df = pd.read_sql_query("SELECT * FROM match_events", conn)

#export to csv
orders_df.to_csv('orders_export.csv', index=False)
matches_df.to_csv('matches_export.csv', index=False)

conn.close()
print("Success! Check your folder for the new .csv files.")