import { useState, useEffect } from 'react';
import { BarChart, Bar, XAxis, YAxis, Tooltip, ResponsiveContainer, CartesianGrid } from 'recharts';
import { motion } from 'framer-motion';
import './App.css';

function App() {
  const [metrics, setMetrics] = useState([]);

  useEffect(() => {
    fetch('http://localhost:3001/api/metrics')
      .then(res => res.json())
      .then(data => {
        console.log("Data from backend:", data);
        setMetrics(data);
      })
      .catch(err => console.error("API Error:", err));
  }, []);

  return (
    <div style={{ padding: '40px', fontFamily: 'sans-serif', backgroundColor: '#f9f9f9', minHeight: '100vh' }}>
      
      <motion.div 
        initial={{ opacity: 0, y: -20 }} 
        animate={{ opacity: 1, y: 0 }} 
        transition={{ duration: 0.8 }}
      >
        <h1 style={{ color: '#cb202d' }}>🏏 Cric-Eats Ops Dashboard</h1>
        <p style={{ color: '#555', fontSize: '18px' }}>Real-time IPL Match-Event & Delivery Correlation</p>
      </motion.div>

      <motion.div 
        initial={{ opacity: 0, scale: 0.9 }} 
        animate={{ opacity: 1, scale: 1 }} 
        transition={{ duration: 0.8, delay: 0.3 }}
        style={{ 
          backgroundColor: 'white', 
          padding: '20px', 
          borderRadius: '12px', 
          boxShadow: '0 4px 12px rgba(0,0,0,0.1)',
          marginTop: '30px',
          height: '400px'
        }}
      >
        <h2>Total Orders by Match Phase</h2>
        
        <ResponsiveContainer width="100%" height="80%">
          <BarChart data={metrics}>
            <CartesianGrid strokeDasharray="3 3" />
            <XAxis dataKey="match_phase" />
            <YAxis />
            <Tooltip />
            <Bar dataKey="total_orders" fill="#cb202d" radius={[4, 4, 0, 0]} />
          </BarChart>
        </ResponsiveContainer>

      </motion.div>
    </div>
  );
}

export default App;