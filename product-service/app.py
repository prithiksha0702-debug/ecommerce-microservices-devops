from flask import Flask, jsonify
from flask_cors import CORS

app = Flask(__name__)
CORS(app)

products = [
    {"id": 1, "name": "Smart Watch", "price": 1500, "image": "⌚"},
    {"id": 2, "name": "Headphones", "price": 2000, "image": "🎧"},
    {"id": 3, "name": "Shoes", "price": 2500, "image": "👟"},
    {"id": 4, "name": "Backpack", "price": 1200, "image": "🎒"},
    {"id": 5, "name": "Camera", "price": 5000, "image": "📷"},
    {"id": 6, "name": "Sunglasses", "price": 800, "image": "🕶️"}
]

@app.route("/products", methods=["GET"])
def get_products():
    return jsonify(products)

@app.route("/health", methods=["GET"])
def health():
    return jsonify({"status": "Product service running"})

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5001)
