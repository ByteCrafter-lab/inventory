from flask import Blueprint, request, jsonify
from src.database import db
from src.models.inventory import InventoryItem

inventory_bp = Blueprint('inventory_bp', __name__, url_prefix='/api/inventory')

@inventory_bp.route('/', methods=['POST'])
def add_item():
    data = request.get_json()
    if not data or not data.get('name') or not data.get('quantity') or not data.get('price'):
        return jsonify({'error': 'Missing required fields: name, quantity, price'}), 400

    new_item = InventoryItem(
        name=data['name'],
        description=data.get('description'),
        quantity=data['quantity'],
        price=data['price'],
        category=data.get('category')
    )
    db.session.add(new_item)
    db.session.commit()
    return jsonify(new_item.to_dict()), 201

@inventory_bp.route('/', methods=['GET'])
def get_all_items():
    items = InventoryItem.query.all()
    return jsonify([item.to_dict() for item in items]), 200

@inventory_bp.route('/<int:item_id>', methods=['GET'])
def get_item(item_id):
    item = InventoryItem.query.get_or_404(item_id)
    return jsonify(item.to_dict()), 200

@inventory_bp.route('/<int:item_id>', methods=['PUT'])
def update_item(item_id):
    item = InventoryItem.query.get_or_404(item_id)
    data = request.get_json()

    if 'name' in data: item.name = data['name']
    if 'description' in data: item.description = data['description']
    if 'quantity' in data: item.quantity = data['quantity']
    if 'price' in data: item.price = data['price']
    if 'category' in data: item.category = data['category']

    db.session.commit()
    return jsonify(item.to_dict()), 200

@inventory_bp.route('/<int:item_id>', methods=['DELETE'])
def delete_item(item_id):
    item = InventoryItem.query.get_or_404(item_id)
    db.session.delete(item)
    db.session.commit()
    return jsonify({'message': 'Item deleted successfully'}), 200

@inventory_bp.route('/search', methods=['GET'])
def search_items():
    name_query = request.args.get('name')
    category_query = request.args.get('category')

    query = InventoryItem.query

    if name_query:
        query = query.filter(InventoryItem.name.ilike(f'%{name_query}%'))
    if category_query:
        query = query.filter(InventoryItem.category.ilike(f'%{category_query}%'))

    items = query.all()
    return jsonify([item.to_dict() for item in items]), 200
