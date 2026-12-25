import React, { useState } from 'react';
import './App.css';

function App() {
  const [form, setForm] = useState({crop:'Tomato',region:'Hyderabad',season:'Kharif',month:7,rainfall:100,temperature:30});
  const [price, setPrice] = useState(null);

  const handleChange = (e) => setForm({...form, [e.target.name]: e.target.value});

  const handlePredict = async () => {
    const res = await fetch("http://localhost:5000/predict", {
      method:"POST",
      headers:{"Content-Type":"application/json"},
      body: JSON.stringify(form)
    });
    const data = await res.json();
    setPrice(data.predicted_price);
  };

  return (
    <div className="container">
      <h1>🌾 Smart Crop Price Predictor</h1>
      <label>Crop</label>
      <select name="crop" onChange={handleChange}>
        <option>Tomato</option><option>Onion</option><option>Paddy</option>
        <option>Wheat</option><option>Maize</option><option>Potato</option>
      </select>
      <label>Region</label>
      <select name="region" onChange={handleChange}>
        <option>Hyderabad</option><option>Bangalore</option><option>Chennai</option>
        <option>Pune</option><option>Delhi</option><option>Kolkata</option>
      </select>
      <label>Season</label>
      <select name="season" onChange={handleChange}>
        <option>Kharif</option><option>Rabi</option><option>Zaid</option>
      </select>
      <label>Month (1-12)</label>
      <input type="number" name="month" value={form.month} onChange={handleChange} />
      <label>Rainfall (mm)</label>
      <input type="number" name="rainfall" value={form.rainfall} onChange={handleChange} />
      <label>Temperature (°C)</label>
      <input type="number" name="temperature" value={form.temperature} onChange={handleChange} />
      <button onClick={handlePredict}>Predict Price</button>
      {price && <h2>Predicted Price: ₹{price} / Quintal</h2>}
    </div>
  );
}
export default App;