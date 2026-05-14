import time
import json
import random
from datetime import datetime

def generate_sensor_data():
    """Generates realistic factory simulation data."""
    # Simulate normal operating conditions with some noise
    power_draw = round(random.uniform(100.0, 150.0), 2)
    temperature = round(random.uniform(65.0, 75.0), 2)
    grid_price = round(random.uniform(0.10, 0.40), 2)  # Price per kWh
    
    # Introduce random anomalies to give our "AI" something to detect
    if random.random() < 0.1:  # 10% chance of a heat anomaly
        temperature += random.uniform(15.0, 30.0)
    if random.random() < 0.05: # 5% chance of price spike
        grid_price += random.uniform(0.50, 1.00)

    payload = {
        "timestamp": datetime.now().isoformat(),
        "machine_1_power_kw": power_draw,
        "machine_1_temp_c": temperature,
        "grid_price_kwh": grid_price,
        "status": "online"
    }
    return payload

if __name__ == "__main__":
    print("🚀 Starting Factory Data Simulator...")
    print("Press Ctrl+C to stop.\n")
    
    try:
        while True:
            data = generate_sensor_data()
            # For now we print it, later we pipe this to our API or MQTT
            print(f"[{data['timestamp']}] 🏭 Data: Temp: {data['machine_1_temp_c']}°C | Power: {data['machine_1_power_kw']}kW | Grid Price: ${data['grid_price_kwh']}")
            time.sleep(2) # Generate new data every 2 seconds
    except KeyboardInterrupt:
        print("\n🛑 Simulation stopped.")
