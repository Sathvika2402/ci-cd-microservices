from flask import Flask, jsonify
import requests

app = Flask(__name__)

USER_SERVICE_URL = "http://user-service:5000/users"

@app.route('/')
def home():
    return jsonify({"message": "Order Service is running!"})

@app.route('/orders')
def get_orders():
    # Call user-service to get users
    try:
        response = requests.get(USER_SERVICE_URL)
        users = response.json().get("users", [])
    except Exception as e:
        users = []
    return jsonify({
        "orders": ["Order1", "Order2", "Order3"],
        "users": users
    })

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5001)

