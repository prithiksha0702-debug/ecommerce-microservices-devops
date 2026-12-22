from flask import Flask, jsonify, request
from flask_cors import CORS

app = Flask(__name__)
CORS(app)

products = {
    1: {"name": "Smart Watch", "price": 1500},
    2: {"name": "Headphones", "price": 2000},
    3: {"name": "Shoes", "price": 2500},
    4: {"name": "Backpack", "price": 1200},
    5: {"name": "Camera", "price": 5000},
    6: {"name": "Sunglasses", "price": 800}
}

cart = []

@app.route("/cart", methods=["GET"])
def get_cart():
    return jsonify(cart)

@app.route("/cart", methods=["POST"])
def add_cart():
    data = request.get_json()
    product_id = data.get("product_id")

    if product_id not in products:
        return jsonify({"error": "Product not found"}), 404

    for item in cart:
        if item["product_id"] == product_id:
            item["quantity"] += 1
            return jsonify(cart)

    product = products[product_id]

    cart.append({
        "product_id": product_id,
        "name": product["name"],
        "price": product["price"],
        "quantity": 1
    })

    return jsonify(cart)

@app.route("/cart", methods=["DELETE"])
def clear_cart():
    cart.clear()
    return jsonify({"message": "Cart cleared"})

@app.route("/health")
def health():
    return jsonify({"status": "Cart service running"})

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5002)
