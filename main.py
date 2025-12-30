from flask import Flask, request, jsonify
from werkzeug.security import generate_password_hash, check_password_hash
import re

app = Flask(__name__)

users_db = {}

def validate_phone_number(phoneNumber):
    pattern = r'^(0|\+84)(3[2-9]|5[2689]|7[06-9]|8[1-9]|9[0-9])[0-9]{7}$'
    return re.match(pattern, phoneNumber) is not None

@app.route("/api/register", methods=["POST"])
def register():
    data = request.get_json()

    if not data:
        return jsonify({"status": "error", "message": "Không có dữ liệu"}), 400

    required_fields = ['username', 'password', 'phoneNumber']
    for field in required_fields:
        if not data.get(field):
            return jsonify({
                "status": "error",
                "message": f"Thiếu thông tin {field}"
            }), 400

    username = data['username']
    password = data['password']
    phoneNumber = data['phoneNumber']

    full_name = data.get('full_name')
    email = data.get('email', '')

    if not validate_phone_number(phoneNumber):
        return jsonify({
            "status": "error",
            "message": "Số điện thoại không hợp lệ"
        }), 400

    if username in users_db:
        return jsonify({
            "status": "error",
            "message": "Tên người dùng đã tồn tại"
        }), 400

    for user in users_db.values():
        if user.get('phoneNumber') == phoneNumber:
            return jsonify({
                "status": "error",
                "message": "Số điện thoại đã được đăng ký"
            }), 400

    if len(password) < 6:
        return jsonify({
            "status": "error",
            "message": "Mật khẩu phải có ít nhất 6 ký tự"
        }), 400

    hashed_password = generate_password_hash(password)

    users_db[username] = {
        'password': hashed_password,
        'phoneNumber': phoneNumber,
        'email': email,
        'full_name': full_name
    }

    return jsonify({
        "status": "success",
        "message": "Đăng ký thành công",
        "user": {
            "username": username,
            "phoneNumber": phoneNumber,
            "email": email,
            "full_name": full_name
        }
    }), 201

@app.route("/api/login", methods=["POST"])
def login():
    data = request.get_json()

    identifier = data.get('identifier') or data.get('username')
    password = data.get('password', '')

    if not identifier or not password:
        return jsonify({"status": "0"}), 400

    user_found = None
    username_found = None

    if identifier in users_db:
        user_found = users_db[identifier]
        username_found = identifier
    else:
        for username, user in users_db.items():
            if user.get('phoneNumber') == identifier:
                user_found = user
                username_found = username
                break

    if not user_found:
        return jsonify({"status": "0"}), 401

    if not check_password_hash(user_found['password'], password):
        return jsonify({"status": "0"}), 401

    return jsonify({
        "status": "success",
        "message": "Đăng nhập thành công",
        "user": {
            "username": username_found,
            "phoneNumber": user_found.get('phoneNumber'),
            "email": user_found.get('email'),
            "full_name": user_found.get('full_name')
        }
    }), 200

@app.route("/api/users", methods=["GET"])
def get_users():
    users = []
    for username, user in users_db.items():
        users.append({
            "username": username,
            "phoneNumber": user.get('phoneNumber'),
            "email": user.get('email'),
            "full_name": user.get('full_name')
        })

    return jsonify({
        "status": "success",
        "count": len(users),
        "users": users
    }), 200

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000, debug=True)
