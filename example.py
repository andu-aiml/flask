from flask import Flask, jsonify, request

app = Flask(__name__)

items = [
    {"id": 1, "task": "Learn Flask", "done": False},
    {"id": 2, "task": "Build a web app", "done": False},
    {"id": 3, "task": "Deploy to Heroku", "done": False}
]

@app.route('/')
def home():
    return "<h1>Hello, Welcome to my todo app!</h1>"


@app.route('/items')
def get_items():
    return jsonify(items)

@app.route('/items/<int:item_id>')
def get_item(item_id):
    item = next((item for item in items if item["id"] == item_id), None)
    return jsonify(item)

@app.route('/items', methods=['POST'])
def create_item():
    if not request.json or 'task' not in request.json:
        return jsonify({"error": "Invalid input"}), 400
    new_item = {
        "id": len(items) + 1,
        "task": request.json.get("task"),
        "done": False
    }
    items.append(new_item)
    return jsonify(new_item), 201

@app.route('/items/<int:item_id>', methods=['PUT'])
def update_item(item_id):
    item = next((item for item in items if item["id"] == item_id), None)
    if not item:
        return jsonify({"error": "Item not found"}), 404
    if not request.json:
        return jsonify({"error": "Invalid input"}), 400
    item["task"] = request.json.get("task", item["task"])
    item["done"] = request.json.get("done", item["done"])
    return jsonify(item)

@app.route('/items/<int:item_id>', methods=['DELETE'])
def delete_item(item_id):
    global items
    items = [item for item in items if item["id"] != item_id]
    return jsonify({"result": "Item deleted"}), 204

if __name__ == '__main__':
    app.run(debug=True)
