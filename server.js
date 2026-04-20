import express from 'express';
import cors from 'cors';
import sqlite3 from 'sqlite3'
sqlite3.verbose();

const app = express();
const PORT = 3001;

app.use(cors());

const db = new sqlite3.Database('./criceats.db', (err) => {
    if(err){
        console.error("Error opeing database" + err.message);
    } else{
        console.log("Connected to the Cric-Eats SQLite database.")
    }
});

app.get('/api/metrics', (req, res) => {
    const query = `
        SELECT 
            m.match_phase,
            COUNT(o.order_id) as total_orders,
            ROUND(AVG(o.surge_multiplier), 2) as avg_surge,
            SUM(CASE WHEN o.delivery_status = "Delayed" THEN 1 ELSE 0 END) as delayed_orders
        FROM orders o
        JOIN match_events m ON o.order_time = m.match_time
        GROUP BY m.match_phase
    `;

    db.all(query, [], (err, rows) => {
        if(err){
            res.status(500).json({error: err.message});
            return;
        }
        res.json(rows);
    })
})

app.listen(PORT, () => {
    console.log(`Server is running on PORT: ${PORT}`);
});