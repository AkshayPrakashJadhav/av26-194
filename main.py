from fastapi import FastAPI, WebSocket, WebSocketDisconnect
from fastapi.middleware.cors import CORSMiddleware
import asyncio
import json
import random
from datetime import datetime

app = FastAPI()

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_methods=["*"],
    allow_headers=["*"],
)

def simulate_ai_models(power, temp, grid_price):
    # Simulate Layer 3 AI Optimisation Engine
    demand_forecast = power * random.uniform(0.95, 1.1)
    
    anomaly_score = 0.0
    if temp > 75 or power > 160:
        anomaly_score = random.uniform(0.7, 0.99)
    else:
        anomaly_score = random.uniform(0.01, 0.15)
        
    maintenance_risk = "Low"
    if temp > 73:
        maintenance_risk = "Medium"
    if temp > 80:
        maintenance_risk = "High"

    # AI Decision Fusion Engine Logic
    decision = None
    if anomaly_score > 0.8:
        decision = {
            "id": int(datetime.now().timestamp() * 1000),
            "action": "Load Shifting",
            "reason": f"Anomaly detected. Score: {anomaly_score:.2f}",
            "confidence": round(anomaly_score * 100, 1),
            "requires_approval": True,
            "status": "pending"
        }
    elif grid_price > 0.35 and power > 130:
        decision = {
            "id": int(datetime.now().timestamp() * 1000),
            "action": "HVAC & Lighting",
            "reason": "Grid price high. Auto-adjusting set points.",
            "confidence": 92.5,
            "requires_approval": False, # Auto-actuation
            "status": "executed"
        }
    
    return {
        "demand": round(demand_forecast, 2),
        "rl_scheduler": "Active (Cost opt)",
        "anomaly_score": round(anomaly_score, 2),
        "maintenance_risk": maintenance_risk,
        "fusion_decision": decision
    }

@app.websocket("/ws/stream")
async def websocket_endpoint(websocket: WebSocket):
    await websocket.accept()
    try:
        while True:
            # Simulate Layer 1 Data
            power = round(random.uniform(100.0, 150.0), 2)
            temp = round(random.uniform(65.0, 75.0), 2)
            grid_price = round(random.uniform(0.10, 0.40), 2)
            
            # Random spikes
            if random.random() < 0.1: power += random.uniform(30, 50)
            if random.random() < 0.05: temp += random.uniform(5, 15)
            if random.random() < 0.05: grid_price += random.uniform(0.2, 0.6)

            # Layer 3 Processing
            ai_data = simulate_ai_models(power, temp, grid_price)

            payload = {
                "time": datetime.now().strftime("%H:%M:%S"),
                "power": power,
                "temp": temp,
                "grid_price": grid_price,
                "efficiency": round(random.uniform(85, 98), 1),
                "ai": ai_data
            }
            await websocket.send_text(json.dumps(payload))
            await asyncio.sleep(2)
    except WebSocketDisconnect:
        print("Client disconnected")
