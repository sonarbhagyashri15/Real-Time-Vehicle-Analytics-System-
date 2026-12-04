
from flask import Flask, jsonify
from flask_cors import CORS
from database import get_all_vehicles

app = Flask(__name__)
CORS(app)


@app.route("/")
def home():
    return jsonify({
        "message": "Vehicle Analytics Backend Running"
    })


@app.route("/api/health")
def health():
    return jsonify({
        "status": "success",
        "message": "Backend is working",
        "detection": "YOLO",
        "tracking": "ByteTrack",
        "database": "PostgreSQL"
    })


@app.route("/api/vehicles")
def vehicles():

    records = get_all_vehicles()

    vehicle_list = []

    for record in records:
        vehicle_list.append({
            "id": record[0],
            "vehicle_id": record[1],
            "vehicle_type": record[2],
            "color": record[3],
            "timestamp": str(record[4]),
            "direction": record[5]
        })

    return jsonify({
        "total_vehicles": len(vehicle_list),
        "vehicles": vehicle_list
    })


if __name__ == "__main__":
    app.run(host="127.0.0.1", port=5000, debug=True)
