from flask import Flask, jsonify
from flask_cors import CORS
import random
from datetime import datetime, timedelta
import json

app = Flask(__name__)
CORS(app)

@app.route("/")
def home():
    return "🚀 EcoFlow Pro Backend v2.0 - Production Ready!"

@app.route("/energy")
def get_energy():
    data = {
        "timestamp": datetime.now().strftime("%H:%M:%S"),
        "solar_generation": round(random.uniform(45, 95), 1),
        "energy_consumption": round(random.uniform(30, 75), 1),
        "battery_level": random.randint(25, 98),
        "grid_price": round(random.uniform(4.2, 11.8), 2)
    }
    return jsonify(data)

@app.route("/decision")
def get_decision():
    solar = random.randint(50, 100)
    consumption = random.randint(30, 80)
    battery = random.randint(20, 100)
    price = round(random.uniform(3.5, 12.5), 2)
    
    if solar > consumption + 10:
        action = "⚡ Charge Battery (Excess Solar)"
    elif battery > 85:
        action = "🔋 Use Battery Power"
    elif price > 9:
        action = "🏠 Solar Priority"
    else:
        action = f"🌐 Grid (₹{price}/kWh)"
    
    return jsonify({
        "recommended_action": action,
        "solar": solar,
        "consumption": consumption,
        "battery": battery,
        "grid_price": price
    })

@app.route("/history")
def get_history():
    now = datetime.now()
    labels = [(now - timedelta(hours=i*3)).strftime("%H:00") for i in range(8)]
    return jsonify({
        "labels": labels,
        "solar": [round(random.uniform(40, 90), 1) for _ in range(8)],
        "consumption": [round(random.uniform(25, 75), 1) for _ in range(8)],
        "battery": [random.randint(15, 95) for _ in range(8)]
    })

@app.route("/weather")
def get_weather():
    return jsonify({
        "city": "Chennai, TN",
        "temp": round(random.uniform(29, 36), 1),
        "humidity": random.randint(60, 85),
        "clouds": random.randint(0, 70),
        "solar_forecast": f"{random.uniform(10.5, 17.2):.1f} kWh",
        "tnes_peak": "₹9.45/kWh (18:00-22:00)"
    })

@app.route("/users")
def get_users():
    return jsonify({
        "total_users": random.randint(45, 180),
        "active_users": random.randint(12, 45),
        "today_logins": random.randint(25, 65)
    })

@app.route("/devices")
def get_devices():
    return jsonify({
        "ac": "ON",
        "lights": "AUTO",
        "ev_charger": "OFF",
        "water_pump": "OFF"
    })

if __name__ == "__main__":
    app.run(debug=True, host='0.0.0.0', port=5000)
