from fastapi import APIRouter, HTTPException
from werkzeug.security import generate_password_hash, check_password_hash
import re

router = APIRouter(prefix="/users", tags=["Users"])

users_db = {}

def validate_phone(phone: str) -> bool:
    pattern = r'^(0|\+84)(3[2-9]|5[2689]|7[06-9]|8[1-9]|9[0-9])[0-9]{7}$'
    return re.match(pattern, phone) is not None


@router.post("/register")
def register(data: dict):
    username = data.get("username")
    password = data.get("password")
    phone = data.get("phoneNumber")
    email = data.get("email", "")
    full_name = data.get("full_name")

    if not username or not password or not phone:
        raise HTTPException(400, "Thiếu thông tin")

    if not validate_phone(phone):
        raise HTTPException(400, "Số điện thoại không hợp lệ")

    if username in users_db:
        raise HTTPException(400, "Username đã tồn tại")

    for u in users_db.values():
        if u["phoneNumber"] == phone:
            raise HTTPException(400, "Số điện thoại đã được đăng ký")

    if len(password) < 6:
        raise HTTPException(400, "Mật khẩu tối thiểu 6 ký tự")

    users_db[username] = {
        "password": generate_password_hash(password),
        "phoneNumber": phone,
        "email": email,
        "full_name": full_name
    }

    return {
        "status": "success",
        "message": "Đăng ký thành công"
    }


@router.post("/login")
def login(data: dict):
    identifier = data.get("identifier") or data.get("username")
    password = data.get("password")

    if not identifier or not password:
        raise HTTPException(400, "Thiếu thông tin đăng nhập")

    user = None
    username_found = None

    if identifier in users_db:
        user = users_db[identifier]
        username_found = identifier
    else:
        for name, u in users_db.items():
            if u["phoneNumber"] == identifier:
                user = u
                username_found = name
                break

    if not user or not check_password_hash(user["password"], password):
        raise HTTPException(401, "Sai tài khoản hoặc mật khẩu")

    return {
        "status": "success",
        "message": "Đăng nhập thành công",
        "user": {
            "username": username_found,
            "phoneNumber": user["phoneNumber"],
            "email": user["email"],
            "full_name": user["full_name"]
        }
    }
@router.put("/update")
def update_user(data: dict):
    phone = data.get("phoneNumber")
    full_name = data.get("full_name")
    email = data.get("email", "")
    new_password = data.get("password")

    if not phone:
        raise HTTPException(400, "Thiếu số điện thoại")

    if not validate_phone(phone):
        raise HTTPException(400, "Số điện thoại không hợp lệ")

    # tìm user theo phone
    user = None
    for u in users_db.values():
        if u["phoneNumber"] == phone:
            user = u
            break

    if not user:
        raise HTTPException(404, "Người dùng không tồn tại")

    if new_password and len(new_password) < 6:
        raise HTTPException(400, "Mật khẩu tối thiểu 6 ký tự")

    # ===== UPDATE =====
    if full_name:
        user["full_name"] = full_name

    if email is not None:
        user["email"] = email

    if new_password:
        user["password"] = generate_password_hash(new_password)

    return {
        "status": "success",
        "message": "Cập nhật thông tin thành công",
        "user": {
            "phoneNumber": user["phoneNumber"],
            "email": user["email"],
            "full_name": user["full_name"]
        }
    }
