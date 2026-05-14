# Energy Efficient Manufacturing Systems

This project implements a 5-layer architecture for an AI-driven energy optimization system in manufacturing.

## Architecture

1. **Layer 1: Data Collection** - Aggregates raw signals (IoT sensors, SCADA, Utility APIs, Weather) into a real-time ingestion bus (MQTT/Kafka).
2. **Layer 2: Preprocessing & Feature Engineering** - Cleans data, engineers features, and synchronizes with a digital twin for safe simulations.
3. **Layer 3: AI Optimisation Engine** - Runs parallel models:
   - Demand Forecasting (LSTM/Prophet)
   - Reinforcement Learning Scheduler
   - Anomaly Detector (Autoencoder/Isolation Forest)
   - Predictive Maintenance (XGBoost/SVM)
4. **Layer 4: Decision & Control Actuation** - Routes recommendations through an operator review gate to physical actuation (HVAC, load shifting, process tuning) or an alert dashboard.
5. **Layer 5: Measurement, Reporting & Continuous Learning** - Measures outcomes against KPIs (Cost, CO2, Efficiency) and feeds data back for continuous model retraining.

## Project Structure
- `/layer1_data_collection` - Ingestion scripts and mock sensor data generators.
- `/layer2_preprocessing` - Data cleaning and Digital Twin logic.
- `/layer3_ai_engine` - Machine Learning models and decision fusion engine.
- `/layer4_actuation` - Control logic for equipment and the operator gate.
- `/layer5_reporting` - KPI calculations and retraining loop.
