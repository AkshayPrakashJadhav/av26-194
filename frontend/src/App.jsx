import React, { useState, useEffect } from 'react';
import { AreaChart, Area, XAxis, YAxis, CartesianGrid, Tooltip, ResponsiveContainer } from 'recharts';
import { Activity, Zap, Thermometer, ShieldAlert, Cpu, Settings, CheckCircle, XCircle, BrainCircuit } from 'lucide-react';
import './index.css';

function App() {
  const [data, setData] = useState([]);
  const [currentMetrics, setCurrentMetrics] = useState({ power: 0, temp: 0, efficiency: 0, grid_price: 0 });
  const [aiStatus, setAiStatus] = useState({
    demand: 0, rl_scheduler: 'Loading', anomaly_score: 0, maintenance_risk: 'Low'
  });
  const [decisions, setDecisions] = useState([]);

  useEffect(() => {
    const ws = new WebSocket('ws://localhost:8000/ws/stream');
    
    ws.onmessage = (event) => {
      const payload = JSON.parse(event.data);
      
      // Update charts
      setData(prev => {
        const newData = [...prev, { time: payload.time, power: payload.power, temp: payload.temp }];
        if (newData.length > 20) return newData.slice(newData.length - 20);
        return newData;
      });

      // Update KPIs
      setCurrentMetrics({
        power: payload.power,
        temp: payload.temp,
        efficiency: payload.efficiency,
        grid_price: payload.grid_price
      });

      // Update AI models
      setAiStatus(payload.ai);

      // Handle decisions
      if (payload.ai.fusion_decision) {
        setDecisions(prev => {
          // Check if decision already exists
          if (prev.find(d => d.id === payload.ai.fusion_decision.id)) return prev;
          return [payload.ai.fusion_decision, ...prev].slice(0, 5);
        });
      }
    };

    return () => ws.close();
  }, []);

  const handleAction = (id, action) => {
    setDecisions(prev => prev.map(d => {
      if (d.id === id) {
        return { ...d, status: action, requires_approval: false };
      }
      return d;
    }));
  };

  return (
    <div className="dashboard">
      <header>
        <h1><Activity className="value-glow-primary" size={28} /> Eco-Twin Dashboard</h1>
        <div style={{display: 'flex', gap: '1.5rem', alignItems: 'center'}}>
           <div style={{display: 'flex', alignItems: 'center', gap: '0.5rem', color: 'var(--text-muted)'}}>
             <span>Grid Price:</span>
             <span style={{color: '#fff', fontWeight: 'bold'}}>${currentMetrics.grid_price}/kWh</span>
           </div>
           <span style={{color: 'var(--success)', display: 'flex', alignItems: 'center', gap: '0.5rem'}}>
             <span className="pulse-dot"></span> System Live
           </span>
        </div>
      </header>

      <div className="main-content">
        {/* Layer 1 & 2: Real-time KPIs */}
        <div className="kpi-grid">
          <div className="glass-panel kpi-card">
            <span className="kpi-label"><Zap size={14}/> Total Power</span>
            <span className="kpi-value value-glow-primary">{currentMetrics.power} kW</span>
          </div>
          <div className="glass-panel kpi-card">
            <span className="kpi-label"><Thermometer size={14}/> Core Temp</span>
            <span className="kpi-value value-glow-alert">{currentMetrics.temp} °C</span>
          </div>
          <div className="glass-panel kpi-card">
            <span className="kpi-label"><Activity size={14}/> Efficiency</span>
            <span className="kpi-value value-glow-success">{currentMetrics.efficiency} %</span>
          </div>
        </div>

        {/* Digital Twin Chart */}
        <div className="glass-panel">
          <h2 className="panel-title">Real-time Digital Twin Feed (Power & Thermal)</h2>
          <div className="chart-container">
            <ResponsiveContainer width="100%" height="100%">
              <AreaChart data={data} margin={{ top: 10, right: 30, left: 0, bottom: 0 }}>
                <defs>
                  <linearGradient id="colorPower" x1="0" y1="0" x2="0" y2="1">
                    <stop offset="5%" stopColor="var(--primary)" stopOpacity={0.5}/>
                    <stop offset="95%" stopColor="var(--primary)" stopOpacity={0}/>
                  </linearGradient>
                </defs>
                <CartesianGrid strokeDasharray="3 3" stroke="var(--border-color)" vertical={false} />
                <XAxis dataKey="time" stroke="var(--text-muted)" fontSize={12} tickLine={false} />
                <YAxis stroke="var(--text-muted)" fontSize={12} tickLine={false} axisLine={false} />
                <Tooltip 
                  contentStyle={{ backgroundColor: 'rgba(20,22,35,0.9)', borderColor: 'var(--primary)', borderRadius: '8px' }}
                  itemStyle={{ color: '#fff' }}
                />
                <Area type="monotone" dataKey="power" stroke="var(--primary)" strokeWidth={3} fillOpacity={1} fill="url(#colorPower)" />
                <Area type="monotone" dataKey="temp" stroke="var(--alert)" strokeWidth={2} fill="transparent" />
              </AreaChart>
            </ResponsiveContainer>
          </div>
        </div>
      </div>

      <div className="side-panel">
        {/* Layer 3: AI Optimisation Engine */}
        <div className="glass-panel">
          <h2 className="panel-title"><BrainCircuit size={18} /> Layer 3: AI Engine</h2>
          <div className="ai-status-grid">
            <div className="ai-module">
              <span className="ai-module-title">Demand Forecast (LSTM)</span>
              <span className="ai-module-val">{aiStatus.demand} kW</span>
            </div>
            <div className="ai-module">
              <span className="ai-module-title">RL Scheduler</span>
              <span className="ai-module-val" style={{color: 'var(--success)'}}>{aiStatus.rl_scheduler}</span>
            </div>
            <div className="ai-module">
              <span className="ai-module-title">Anomaly (Autoencoder)</span>
              <span className={`ai-module-val ${aiStatus.anomaly_score > 0.5 ? 'text-alert' : 'text-success'}`}>
                {aiStatus.anomaly_score}
              </span>
            </div>
            <div className="ai-module">
              <span className="ai-module-title">Predictive Maintenance</span>
              <span className={`ai-module-val ${aiStatus.maintenance_risk === 'Low' ? 'text-success' : 'text-alert'}`}>
                {aiStatus.maintenance_risk}
              </span>
            </div>
          </div>
        </div>

        {/* Layer 4: Operator Review Gate */}
        <div className="glass-panel" style={{flex: 1}}>
          <h2 className="panel-title"><ShieldAlert size={18} /> Layer 4: Operator Gate</h2>
          <div className="alert-list">
            {decisions.length === 0 ? (
              <div style={{color: 'var(--text-muted)', textAlign: 'center', marginTop: '2rem'}}>No active decisions.</div>
            ) : null}
            {decisions.map((d, i) => (
              <div key={i} className={`decision-card ${d.requires_approval ? 'pending' : d.status}`}>
                <div className="decision-header">
                  <strong>{d.action}</strong>
                  <span className="confidence">{d.confidence}% Conf.</span>
                </div>
                <p className="decision-reason">{d.reason}</p>
                
                {d.requires_approval ? (
                  <div className="decision-actions">
                    <button className="btn-approve" onClick={() => handleAction(d.id, 'approved')}>
                      <CheckCircle size={16} /> Approve
                    </button>
                    <button className="btn-reject" onClick={() => handleAction(d.id, 'rejected')}>
                      <XCircle size={16} /> Reject
                    </button>
                  </div>
                ) : (
                  <div className={`status-badge ${d.status}`}>
                    {d.status.toUpperCase()}
                  </div>
                )}
              </div>
            ))}
          </div>
        </div>
      </div>
    </div>
  );
}

export default App;
