from flask import Flask, jsonify
import requests

app = Flask(__name__)

ORDER_SERVICE_URL = "http://order-service:5001/orders"

@app.route('/')
def home():
    return jsonify({"message": "Product Service is running!"})

@app.route('/products')
def get_products():
    # Call order-service to get orders (and users indirectly)
    try:
        response = requests.get(ORDER_SERVICE_URL)
        orders = response.json().get("orders", [])
        users = response.json().get("users", [])
    except Exception as e:
        orders = []
        users = []
    
    return jsonify({
        "products": ["Product1", "Product2", "Product3"],
        "orders": orders,
        "users": users
    })

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5002)

