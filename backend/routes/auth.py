# backend/routes/auth.py
from flask import Blueprint, request, jsonify
from db import get_db

auth_bp = Blueprint("auth", __name__)

@auth_bp.route("/login", methods=["POST"])
def login():
    data = request.json
    username = data.get("TenDangNhap")
    password = data.get("MatKhau")

    db = get_db()
    cursor = db.cursor(dictionary=True)
    
    # Kiểm tra User và Trạng thái (TrangThai = 1 là đang hoạt động)
    cursor.execute("""
        SELECT ID, Role_ID, TenDangNhap 
        FROM User 
        WHERE TenDangNhap = %s AND MatKhau = %s AND TrangThai = 1
    """, (username, password))
    
    user = cursor.fetchone()
    
    if user:
        # Ghi Log đăng nhập (LogType = 'LOGIN')
        cursor.execute("""
            INSERT INTO Log (User_ID, LogType, MoTa, CreatedAt, Acknowledged)
            VALUES (%s, 'LOGIN', 'Người dùng đăng nhập thành công', NOW(), 1)
        """, (user["ID"],))
        db.commit()

        return jsonify({
            "status": "success",
            "message": "Đăng nhập thành công",
            "user": user # Frontend sẽ lưu thông tin này vào localStorage/Session
        })
    else:
        return jsonify({"status": "error", "message": "Sai tài khoản, mật khẩu hoặc tài khoản bị khóa"}), 401