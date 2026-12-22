const PRODUCT_API = "http://YOUR_EC2_PUBLIC_IP:5001";
const CART_API = "http://YOUR_EC2_PUBLIC_IP:5002";
const ORDER_API = "http://YOUR_EC2_PUBLIC_IP:5003";

let cart = [];

async function loadProducts() {
    try {
        const response = await fetch(`${PRODUCT_API}/products`);
        const products = await response.json();

        document.getElementById("product-list").innerHTML =
            products.map(product => `
                <div class="product">
                    <div class="emoji">${product.image}</div>
                    <h3>${product.name}</h3>
                    <p>₹${product.price}</p>
                    <button onclick="addToCart(${product.id})">
                        Add to Cart
                    </button>
                </div>
            `).join("");
    } catch (error) {
        document.getElementById("product-list").innerText =
            "Unable to load products. Please try again.";
    }
}

async function addToCart(productId) {
    await fetch(`${CART_API}/cart`, {
        method: "POST",
        headers: {"Content-Type": "application/json"},
        body: JSON.stringify({product_id: productId})
    });

    loadCart();
}

async function loadCart() {
    const response = await fetch(`${CART_API}/cart`);
    cart = await response.json();

    document.getElementById("cart-items").innerHTML =
        cart.map(item => `
            <p>${item.name} × ${item.quantity} = ₹${item.price * item.quantity}</p>
        `).join("") || "Your cart is empty";

    const total = cart.reduce(
        (sum, item) => sum + item.price * item.quantity, 0
    );

    document.getElementById("total").innerText = `Total: ₹${total}`;
}

async function placeOrder() {
    if (cart.length === 0) {
        document.getElementById("message").innerText =
            "Your cart is empty!";
        return;
    }

    const response = await fetch(`${ORDER_API}/orders`, {
        method: "POST",
        headers: {"Content-Type": "application/json"},
        body: JSON.stringify({items: cart})
    });

    const result = await response.json();

    document.getElementById("message").innerText =
        `Order placed successfully! Order ID: ${result.order_id}`;

    await fetch(`${CART_API}/cart`, {method: "DELETE"});
    loadCart();
}

loadProducts();
loadCart();
