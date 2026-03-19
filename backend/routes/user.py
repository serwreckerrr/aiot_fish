# backend/routes/user.py
from flask import Blueprint, request, jsonify
from db import get_db

user_bp = Blueprint("user", __name__)

# 1. Lấy danh sách toàn bộ User và các khu vực họ được phân quyền
@user_bp.route("", methods=["GET"])
def get_all_users():
    db = get_db()
    cursor = db.cursor(dictionary=True)
    
    # Lấy thông tin cơ bản của User và Role
    cursor.execute("""
        SELECT u.ID, u.TenDangNhap, u.TrangThai, r.RoleName, r.ID as Role_ID
        FROM User u
        JOIN Role r ON u.Role_ID = r.ID
    """)
    users = cursor.fetchall()
    
    # Lấy danh sách phân quyền khu vực cho từng User
    for user in users:
        cursor.execute("""
            SELECT kv.ID, kv.LoaiHaiSan 
            FROM User_Area ua
            JOIN KhuVuc kv ON ua.KhuVuc_ID = kv.ID
            WHERE ua.User_ID = %s
        """, (user["ID"],))
        user["KhuVucQuanLy"] = cursor.fetchall()

    return jsonify(users)

# 2. Tạo User mới (Kèm phân quyền khu vực)
@user_bp.route("", methods=["POST"])
def add_user():
    data = request.json
    # data ví dụ: {"TenDangNhap": "congnhan1", "MatKhau": "123", "Role_ID": 2, "KhuVuc_IDs": [1, 2]}
    
    db = get_db()
    cursor = db.cursor()
    
    try:
        # Thêm user
        cursor.execute("""
            INSERT INTO User (TenDangNhap, MatKhau, Role_ID, TrangThai)
            VALUES (%s, %s, %s, 1)
        """, (data["TenDangNhap"], data["MatKhau"], data["Role_ID"]))
        
        user_id = cursor.lastrowid
        
        # Thêm phân quyền khu vực
        khuvuc_ids = data.get("KhuVuc_IDs", [])
        for kv_id in khuvuc_ids:
            cursor.execute("""
                INSERT INTO User_Area (User_ID, KhuVuc_ID) VALUES (%s, %s)
            """, (user_id, kv_id))
            
        db.commit()
        return jsonify({"status": "success", "message": "Tạo người dùng thành công!"})
    except Exception as e:
        db.rollback()
        return jsonify({"status": "error", "message": str(e)}), 400

# 3. Cập nhật phân quyền khu vực cho 1 User cụ thể
@user_bp.route("/<int:user_id>/areas", methods=["PUT"])
def update_user_areas(user_id):
    data = request.json
    khuvuc_ids = data.get("KhuVuc_IDs", []) # Danh sách ID khu vực mới, VD: [1, 3]
    
    db = get_db()
    cursor = db.cursor()
    
    try:
        # Bước 1: Xóa tất cả các quyền khu vực cũ của user này
        cursor.execute("DELETE FROM User_Area WHERE User_ID = %s", (user_id,))
        
        # Bước 2: Thêm các quyền khu vực mới
        for kv_id in khuvuc_ids:
            cursor.execute("""
                INSERT INTO User_Area (User_ID, KhuVuc_ID) VALUES (%s, %s)
            """, (user_id, kv_id))
            
        db.commit()
        
        # Ghi log thao tác phân quyền (Tùy chọn, giả định Admin đang thao tác)
        # cursor.execute("INSERT INTO Log (...) VALUES (...)")
        
        return jsonify({"status": "success", "message": "Cập nhật phân quyền thành công!"})
    except Exception as e:
        db.rollback()
        return jsonify({"status": "error", "message": str(e)}), 400
        
# 4. API Dành riêng cho Công nhân đăng nhập: Lấy ra các thiết bị/ao mà họ được phép thấy
@user_bp.route("/<int:user_id>/my-ponds", methods=["GET"])
def get_my_ponds(user_id):
    # API này gọi sau khi login để load danh sách Ao và Thiết bị mà user này có quyền truy cập
    db = get_db()
    cursor = db.cursor(dictionary=True)
    
    cursor.execute("""
        SELECT antb.*, kv.LoaiHaiSan 
        FROM AoNuoi_TramBien antb
        JOIN KhuVuc kv ON antb.KhuVuc_ID = kv.ID
        JOIN User_Area ua ON kv.ID = ua.KhuVuc_ID
        WHERE ua.User_ID = %s
    """, (user_id,))
    
    my_ponds = cursor.fetchall()
    return jsonify(my_ponds)