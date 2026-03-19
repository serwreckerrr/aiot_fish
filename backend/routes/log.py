# backend/routes/log.py
from flask import Blueprint, request, jsonify
from db import get_db

log_bp = Blueprint("log", __name__)

# ==========================================
# PHẦN 1: CẢNH BÁO (WARNINGS)
# ==========================================

# 1. Lấy danh sách cảnh báo (Có filter Đã xử lý / Chưa xử lý)
@log_bp.route("/warnings", methods=["GET"])
def get_warnings():
    # Frontend có thể truyền param: ?status=unacknowledged
    status_filter = request.args.get("status") 
    
    db = get_db()
    cursor = db.cursor(dictionary=True)
    
    query = """
        SELECT l.*, u.TenDangNhap 
        FROM Log l
        LEFT JOIN User u ON l.User_ID = u.ID
        WHERE l.LogType = 'WARNING'
    """
    
    if status_filter == "unacknowledged":
        query += " AND l.Acknowledged = 0"
        
    query += " ORDER BY l.CreatedAt DESC"
    
    cursor.execute(query)
    return jsonify(cursor.fetchall())

# 2. Xử lý cảnh báo (Mark as Acknowledged)
@log_bp.route("/warnings/<int:log_id>/ack", methods=["PUT"])
def acknowledge_warning(log_id):
    data = request.json
    user_id = data.get("User_ID") # ID của user (Công nhân/Admin) thực hiện click xử lý
    
    db = get_db()
    cursor = db.cursor()
    
    try:
        cursor.execute("""
            UPDATE Log 
            SET Acknowledged = 1, MoTa = CONCAT(MoTa, ' (Đã xử lý bởi User ID: ', %s, ')')
            WHERE ID = %s
        """, (user_id, log_id))
        db.commit()
        return jsonify({"status": "success", "message": "Đã đánh dấu xử lý!"})
    except Exception as e:
        db.rollback()
        return jsonify({"status": "error", "message": str(e)}), 400

# ==========================================
# PHẦN 2: NHẬT KÝ (ACTIVITIES)
# ==========================================

# 3. Lấy danh sách nhật ký hệ thống (Login, Điều khiển thiết bị...)
@log_bp.route("/activities", methods=["GET"])
def get_activities():
    db = get_db()
    cursor = db.cursor(dictionary=True)
    
    # Lấy các log KHÁC 'WARNING'
    cursor.execute("""
        SELECT l.*, u.TenDangNhap 
        FROM Log l
        LEFT JOIN User u ON l.User_ID = u.ID
        WHERE l.LogType != 'WARNING'
        ORDER BY l.CreatedAt DESC
        LIMIT 100
    """)
    return jsonify(cursor.fetchall())