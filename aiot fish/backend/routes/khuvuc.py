from flask import Blueprint, request, jsonify
from db import get_db

khuvuc_bp = Blueprint("khuvuc", __name__)

# GET all regions
@khuvuc_bp.route("", methods=["GET"])
def get_all():
    db = get_db()
    cursor = db.cursor(dictionary=True)
    cursor.execute("SELECT * FROM KhuVuc")
    return jsonify(cursor.fetchall())

# ADD region
@khuvuc_bp.route("", methods=["POST"])
def add():
    loai = request.json["LoaiHaiSan"]
    db = get_db()
    cursor = db.cursor(dictionary=True)
    
    # Kiểm tra số lượng vùng nuôi hiện tại
    cursor.execute("SELECT COUNT(*) as total FROM KhuVuc")
    result = cursor.fetchone()
    if result["total"] >= 5:
        return jsonify({"status": "error", "message": "Đã đạt giới hạn tối đa 5 vùng nuôi!"}), 400

    cursor.execute("INSERT INTO KhuVuc (LoaiHaiSan) VALUES (%s)", (loai,))
    db.commit()
    return jsonify({"status": "added"})

# DELETE region
@khuvuc_bp.route("/<int:id>", methods=["DELETE"])
def delete(id):
    db = get_db()
    cursor = db.cursor()
    cursor.execute("DELETE FROM KhuVuc WHERE ID=%s", (id,))
    db.commit()
    return {"status": "deleted"}

# UPDATE region (FR8 - Cập nhật vùng nuôi)
@khuvuc_bp.route("/<int:id>", methods=["PUT"])
def update(id):
    data = request.json
    db = get_db()
    cursor = db.cursor()
    
    # Giả định frontend sẽ gửi lên TenKhuVuc và LoaiHaiSan
    cursor.execute("""
        UPDATE KhuVuc 
        SET TenKhuVuc = %s, LoaiHaiSan = %s 
        WHERE ID = %s
    """, (data.get("TenKhuVuc"), data.get("LoaiHaiSan"), id))
    
    db.commit()
    return jsonify({"status": "updated", "id": id})