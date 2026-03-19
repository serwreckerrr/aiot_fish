from flask import Blueprint, request, jsonify
from db import get_db
from datetime import datetime

sensor_bp = Blueprint("sensor", __name__)

# receive data from gateway
@sensor_bp.route("", methods=["POST"])
def receive_data():
    data = request.json

    db = get_db()
    cursor = db.cursor()

    cursor.execute("""
        INSERT INTO DuLieuQuanTrac (ID, ThietBiTaiBien_ID, created_at, value)
        VALUES (%s, %s, %s, %s)
    """, (
        data["id"],
        data["device_id"],
        datetime.now(),
        data["value"]
    ))

    db.commit()

    return {"status": "saved"}

# GET latest sensor data (FR2 - Hiển thị dữ liệu môi trường)
@sensor_bp.route("/latest", methods=["GET"])
def get_latest_data():
    db = get_db()
    cursor = db.cursor(dictionary=True)
    
    # Lấy 10 kết quả đo mới nhất, sắp xếp theo thời gian giảm dần
    cursor.execute("""
        SELECT ID, ThietBiTaiBien_ID, created_at, value 
        FROM DuLieuQuanTrac 
        ORDER BY created_at DESC 
        LIMIT 10
    """)
    
    return jsonify(cursor.fetchall())

# API này có thể được gọi định kỳ bởi Frontend
@sensor_bp.route("/check-offline", methods=["GET"])
def check_offline():
    db = get_db()
    cursor = db.cursor(dictionary=True)
    
    # Tìm các thiết bị có LastActive cũ hơn 5 tiếng
    cursor.execute("""
        SELECT ID, TramBien_ID, LastActive 
        FROM ThietBiTaiBien 
        WHERE LastActive < NOW() - INTERVAL 5 HOUR
    """)
    offline_devices = cursor.fetchall()
    
    if offline_devices:
        # Trong thực tế, bạn sẽ ghi vào bảng Log hoặc gửi Notification (FR19) ở đây
        return jsonify({"status": "warning", "offline_devices": offline_devices})
    
    return jsonify({"status": "ok", "message": "Tất cả thiết bị đều hoạt động bình thường."})