import sqlite3

#connection
conn = sqlite3.connect('criceats.db')

#cursor : carries the sql commands to db
cursor = conn.cursor()

#create the match events table
cursor.execute('''
CREATE TABLE IF NOT EXISTS match_events (
    event_id INTEGER PRIMARY KEY AUTOINCREMENT,
    match_time TEXT,
    match_phase TEXT,
    event_type TEXT
)
''')

#this table is to track every fake food order we generate
cursor.execute('''
CREATE TABLE IF NOT EXISTS orders (
    order_id INTEGER PRIMARY KEY AUTOINCREMENT,
    order_time TEXT,
    order_value INTEGER,
    surge_multiplier REAL,
    delivery_status TEXT
)
''')

conn.commit()
conn.close()

print("Success! The Cric-Eats db has been created.")
