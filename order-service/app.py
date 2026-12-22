from flask import Flask, jsonify, request
from flask_cors import CORS
import uuid

app = Flask(__name__)
CORS(app)

orders = []

@app.route("/orders", methods=["POST"])
def create_order():
    data = request.get_json()
    items = data.get("items", [])

    if not items:
        return jsonify({"error": "Order cannot be empty"}), 400

    total = sum(
        item["price"] * item["quantity"]
        for item in items
    )

    order = {
        "order_id": str(uuid.uuid4())[:8],
        "items": items,
        "total": total,
        "status": "Confirmed"
    }

    orders.append(order)

    return jsonify(order), 201

@app.route("/orders", methods=["GET"])
def get_orders():
    return jsonify(orders)

@app.route("/health")
def health():
    return jsonify({"status": "Order service running"})

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5003)
