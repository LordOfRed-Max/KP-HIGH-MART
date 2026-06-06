from flask import Flask, jsonify, render_template

app = Flask(__name__)

# Mock Data for Future Electronics (2080 Edition)
products_db = {
    "mobile": [
        {"id": 1, "name": "Quantum X1", "brand": "Cyberdyne", "specs": "128GB Quantum RAM / Sub-atomic storage", "price": "1,200 Credits"},
        {"id": 2, "name": "Nova Phone", "brand": "Arasaka", "specs": "Holographic projection / Neural link ready", "price": "2,400 Credits"}
    ],
    "laptop": [
        {"id": 3, "name": "Cortex Rig Pro", "brand": "Weyland", "specs": "Biochemical processor / Eternal Battery", "price": "4,500 Credits"}
    ],
    "pc": [
        {"id": 4, "name": "Nexus Multi-Threader", "brand": "Tyrell", "specs": "12th Gen Dark Matter GPU / Liquid Nitrogen Cooled", "price": "8,900 Credits"}
    ]
}

@app.route('/')
def home():
    # Serves the main front-end template
    return "KP HiMart Server Engine Online V8.0"

@app.route('/api/products/<category>', methods=['GET'])
def get_products(category):
    # Returns products based on category requested by JavaScript
    category_lower = category.lower()
    if category_lower in products_db:
        return jsonify({"status": "SUCCESS", "data": products_db[category_lower]})
    return jsonify({"status": "ERROR", "message": "Category terminal not found"}), 404

if __name__ == '__main__':
    # Running server locally
    app.run(debug=True, port=5000)