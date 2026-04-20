import sqlite3
import pandas as pd 

print("Analyzing Cric-Eacts Data...\n")

#connect 
conn = sqlite3.connect('criceats.db')

#inning break surge analysis
print("----INSIGT 1: Order Volume by Match Phase---")
query1 = """
    SELECT
        m.match_phase AS 'Match Phase',
        COUNT(o.order_id) AS 'Total Orders',
        ROUND(AVG(o.surge_multiplier), 2) AS 'Avg Surge Multiplier'
    FROM orders o
    JOIN match_events m ON order_time = m.match_time
    GROUP BY m.match_phase
    ORDER BY 'Total Orders' DESC;
"""
#using pandas
df1 = pd.read_sql_query(query1, conn)
print(df1.to_string(index=False))
print('\n' + '='*50 + '\n')

print("----INSIGHT 2: Delivery Delays by Match Phase ----")
query2 = """
    SELECT
        m.match_phase AS 'Match Phase',
        o.delivery_status AS 'Delivery Status',
        COUNT(o.order_id) AS 'Number of Orders'
    FROM orders o
    JOIN match_events m ON o.order_time = m.match_time
    GROUP BY m.match_phase, o.delivery_status
    ORDER BY m.match_phase, 'Number of Orders' DESC;
"""

df2 = pd.read_sql_query(query2, conn)
print(df2.to_string(index=False))
print('\n')

conn.close()