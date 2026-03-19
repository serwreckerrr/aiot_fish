# backend/routes/schedule.py
from flask import Blueprint, request, jsonify
from db import get_db

schedule_bp = Blueprint("schedule", __name__)

# 1. (DÀNH CHO FRONTEND) Lấy toàn bộ lịch trình
@schedule_bp.route("", methods=["GET"])
def get_all_schedules():
    db = get_db()
    cursor = db.cursor(dictionary=True)
    
    # ĐÃ SỬA: Lấy LoaiThietBi từ bảng ThietBiDieuKhien thay vì TenThietBi
    cursor.execute("""
        SELECT lt.start_time, lt.end_time, lt.ThietBiTaiBien_ID, tbdk.LoaiThietBi 
        FROM LichTrinh lt
        JOIN ThietBiDieuKhien tbdk ON lt.ThietBiTaiBien_ID = tbdk.ThietBiTaiBien_ID
        ORDER BY lt.start_time DESC
    """)
    schedules = cursor.fetchall()
    
    for s in schedules:
        if s["start_time"]:
            s["start_time"] = s["start_time"].isoformat()
        if s["end_time"]:
            s["end_time"] = s["end_time"].isoformat()
            
    return jsonify(schedules)

# 2. (DÀNH CHO FRONTEND) Thêm lịch trình mới
@schedule_bp.route("", methods=["POST"])
def add_schedule():
    data = request.json
    db = get_db()
    cursor = db.cursor()
    try:
        cursor.execute("""
            INSERT INTO LichTrinh (start_time, end_time, ThietBiTaiBien_ID)
            VALUES (%s, %s, %s)
        """, (data["start_time"], data["end_time"], data["ThietBiTaiBien_ID"]))
        
        db.commit()
        return jsonify({"status": "success", "message": "Đã thêm lịch trình!"})
    except Exception as e:
        db.rollback()
        return jsonify({"status": "error", "message": "Lỗi: " + str(e)}), 400

# 3. (DÀNH CHO FRONTEND) Xóa lịch trình
@schedule_bp.route("", methods=["DELETE"])
def delete_schedule():
    data = request.json 
    db = get_db()
    cursor = db.cursor()
    try:
        cursor.execute("""
            DELETE FROM LichTrinh 
            WHERE start_time = %s AND ThietBiTaiBien_ID = %s
        """, (data["start_time"], data["ThietBiTaiBien_ID"]))
        
        db.commit()
        return jsonify({"status": "success", "message": "Đã xóa lịch trình!"})
    except Exception as e:
        db.rollback()
        return jsonify({"status": "error", "message": str(e)}), 400

# 4. (DÀNH CHO GATEWAY) Lấy lịch trình của 1 thiết bị cụ thể
@schedule_bp.route("/gateway/<int:thietbi_id>", methods=["GET"])
def get_schedule_for_gateway(thietbi_id):
    db = get_db()
    cursor = db.cursor(dictionary=True)
    
    cursor.execute("""
        SELECT start_time, end_time 
        FROM LichTrinh 
        WHERE ThietBiTaiBien_ID = %s 
          AND end_time >= NOW() 
    """, (thietbi_id,))
    
    schedules = cursor.fetchall()
    for s in schedules:
        if s["start_time"]:
            s["start_time"] = s["start_time"].isoformat()
        if s["end_time"]:
            s["end_time"] = s["end_time"].isoformat()
        
    return jsonify({"thietbi_id": thietbi_id, "schedules": schedules})