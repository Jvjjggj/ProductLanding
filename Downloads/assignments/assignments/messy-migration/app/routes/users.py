from flask import Blueprint, request, jsonify
import sqlite3
import json

users_bp = Blueprint('users', __name__)

# Connect to the DB once at module level
conn = sqlite3.connect('users.db', check_same_thread=False)
cursor = conn.cursor()

@users_bp.route('/users', methods=['GET'])
def get_all_users():
    cursor.execute("SELECT * FROM users")
    users = cursor.fetchall()
    return jsonify(users)

@users_bp.route('/user/<user_id>', methods=['GET'])
def get_user(user_id):
    cursor.execute("SELECT * FROM users WHERE id = ?", (user_id,))
    user = cursor.fetchone()
    if user:
        return jsonify(user)
    return "User not found", 404

@users_bp.route('/users', methods=['POST'])
def create_user():
    data = request.get_json()
    name = data['name']
    email = data['email']
    password = data['password']
    cursor.execute("INSERT INTO users (name, email, password) VALUES (?, ?, ?)",
                   (name, email, password))
    conn.commit()
    return "User created", 201

@users_bp.route('/user/<user_id>', methods=['PUT'])
def update_user(user_id):
    data = request.get_json()
    name = data.get('name')
    email = data.get('email')
    if name and email:
        cursor.execute("UPDATE users SET name = ?, email = ? WHERE id = ?",
                       (name, email, user_id))
        conn.commit()
        return "User updated"
    return "Invalid data", 400

@users_bp.route('/user/<user_id>', methods=['DELETE'])
def delete_user(user_id):
    cursor.execute("DELETE FROM users WHERE id = ?", (user_id,))
    conn.commit()
    return f"User {user_id} deleted"

@users_bp.route('/search', methods=['GET'])
def search_users():
    name = request.args.get('name')
    if not name:
        return "Please provide a name to search", 400
    cursor.execute("SELECT * FROM users WHERE name LIKE ?", (f"%{name}%",))
    users = cursor.fetchall()
    return jsonify(users)

@users_bp.route('/login', methods=['POST'])
def login():
    data = request.get_json()
    email = data['email']
    password = data['password']
    cursor.execute("SELECT * FROM users WHERE email = ? AND password = ?",
                   (email, password))
    user = cursor.fetchone()
    if user:
        return jsonify({"status": "success", "user_id": user[0]})
    return jsonify({"status": "failed"}), 401
