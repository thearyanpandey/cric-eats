import sqlite3
import random

print("Starting the Cric-Eats simulation engine...")

#connect the db
conn = sqlite3.connect('criceats.db')
cursor = conn.cursor()

#we'll loop through 40 overs 
for over in range(1, 41):

    #----determine the match phase----
    if over == 20:
        phase = "Innings Break"
        number_of_order = random.randint(150, 250)
        surge_multiplier = 2.5
    
    elif (over <= 6) or (over >= 21 and over <= 26):
        phase = "Powerplay"
        number_of_order = random.randint(30, 60)
        surge_multiplier = 1.2
    
    elif (over >= 16 and over <= 19) or (over >= 36 and over <= 40):
        phase = "Death Overs"
        number_of_order = random.randint(40, 80)
        surge_multiplier = 1.25
    
    else:
        phase = "Middle Overs"
        number_of_order = random.randint(15, 35)
        surge_multiplier = 1.0
    
    #---log the match event----
    cursor.execute('''
        INSERT INTO match_events (match_time, match_phase, event_type)
        VALUES (?, ? ,?)
    ''', (f"Over {over}", phase, "Over Completed"))

    #---generate the food order---
    for _ in range(number_of_order):
        order_value = random.randint(200, 800) 

        #80% chance it's delivered on time, 20% delayed due to match traffic
        status = "Delivered On-Time" if random.random() > 0.2 else "Delayed"

        cursor.execute('''
            INSERT INTO orders (order_time, order_value, surge_multiplier, delivery_status)
            VALUES(?, ?,  ?, ?)
        ''', (f"Over {over}", order_value, surge_multiplier, status))

conn.commit()
conn.close()

print("Simulation complete! Thousands of fake orders have been injected into your db.")
