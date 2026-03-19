from flask import Blueprint, request, jsonify
from db import get_db

aonuoi_bp = Blueprint("aonuoi", __name__)

# GET ponds
@aonuoi_bp.route("", methods=["GET"])
def get_all():
    db = get_db()
    cursor = db.cursor(dictionary=True)
    cursor.execute("SELECT * FROM AoNuoi_TramBien")
    return jsonify(cursor.fetchall())

# ADD pond
@aonuoi_bp.route("", methods=["POST"])
def add():
    data = request.json
    db = get_db()
    cursor = db.cursor(dictionary=True)

    # Kiểm tra số lượng ao trong vùng này
    cursor.execute("SELECT COUNT(*) as total FROM AoNuoi_TramBien WHERE KhuVuc_ID = %s", (data["KhuVuc_ID"],))
    result = cursor.fetchone()
    if result["total"] >= 3:
        return jsonify({"status": "error", "message": "Vùng này đã đạt tối đa 3 ao nuôi!"}), 400

    cursor.execute("""
        INSERT INTO AoNuoi_TramBien (AoNuoi_ID, KhuVuc_ID, DienTich, TramBien_ID)
        VALUES (%s, %s, %s, %s)
    """, (data["AoNuoi_ID"], data["KhuVuc_ID"], data["DienTich"], data["TramBien_ID"]))

    db.commit()
    return jsonify({"status": "added"})


# GET: Lấy cấu hình ngưỡng của một ao (Dành cho Gateway và Dashboard)
@aonuoi_bp.route("/<int:ao_id>/config", methods=["GET"])
def get_config(ao_id):
    db = get_db()
    cursor = db.cursor(dictionary=True)
    
    # Kết hợp bảng AoNuoi_CamBien và CamBien để biết ngưỡng của từng loại cảm biến
    cursor.execute("""
        SELECT cb.LoaiCamBien, anc.min_value, anc.max_value 
        FROM AoNuoi_CamBien anc
        JOIN CamBien cb ON anc.ThietBiTaiBien_ID = cb.ThietBiTaiBien_ID
        WHERE anc.AoNuoi_ID = %s
    """, (ao_id,))
    
    configs = cursor.fetchall()
    return jsonify({"ao_id": ao_id, "configs": configs})

# PUT: Cập nhật ngưỡng từ Dashboard
@aonuoi_bp.route("/<int:ao_id>/config", methods=["PUT"])
def update_config(ao_id):
    data = request.json # Ví dụ frontend gửi: {"LoaiCamBien": "TEMP", "min_value": 30, "max_value": 40}
    db = get_db()
    cursor = db.cursor()

    loai_cam_bien = data.get("LoaiCamBien")
    min_val = data.get("min_value")
    max_val = data.get("max_value")

    # Cập nhật min/max dựa trên loại cảm biến của ao đó
    cursor.execute("""
        UPDATE AoNuoi_CamBien anc
        JOIN CamBien cb ON anc.ThietBiTaiBien_ID = cb.ThietBiTaiBien_ID
        SET anc.min_value = %s, anc.max_value = %s
        WHERE anc.AoNuoi_ID = %s AND cb.LoaiCamBien = %s
    """, (min_val, max_val, ao_id, loai_cam_bien))

    db.commit()
    return jsonify({"status": "success", "message": f"Đã cập nhật ngưỡng cho {loai_cam_bien}"})