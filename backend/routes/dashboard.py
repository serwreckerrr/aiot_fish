# backend/routes/dashboard.py
from flask import Blueprint, jsonify
from db import get_db

dashboard_bp = Blueprint("dashboard", __name__)

@dashboard_bp.route("/summary", methods=["GET"])
def get_summary():
    db = get_db()
    cursor = db.cursor(dictionary=True)
    
    # 1. Thống kê nhanh (Cards)
    cursor.execute("SELECT COUNT(*) as total_khuvuc FROM KhuVuc")
    khuvuc = cursor.fetchone()["total_khuvuc"]
    
    cursor.execute("SELECT COUNT(*) as total_vunuoi FROM VuNuoi")
    vunuoi = cursor.fetchone()["total_vunuoi"]
    
    cursor.execute("SELECT COUNT(*) as total_aonuoi FROM AoNuoi_TramBien")
    aonuoi = cursor.fetchone()["total_aonuoi"]
    
    cursor.execute("SELECT COUNT(*) as unhandled_logs FROM Log WHERE Acknowledged = 0")
    logs = cursor.fetchone()["unhandled_logs"]

    cursor.execute("SELECT SUM(DienTich) as total_area FROM AoNuoi_TramBien")
    area = cursor.fetchone()["total_area"] or 0

    # 2. Thông tin từng khu vực (ĐÃ SỬA: Chỉ lấy ID và LoaiHaiSan theo đúng schema)
    cursor.execute("""
        SELECT 
            kv.ID as KhuVuc_ID, 
            kv.LoaiHaiSan,
            COUNT(DISTINCT antb.AoNuoi_ID) as so_ao,
            SUM(antb.DienTich) as tong_dien_tich
        FROM KhuVuc kv
        LEFT JOIN AoNuoi_TramBien antb ON kv.ID = antb.KhuVuc_ID
        GROUP BY kv.ID
    """)
    khuvuc_details = cursor.fetchall()

    return jsonify({
        "cards": {
            "khu_vuc": khuvuc,
            "vu_nuoi": vunuoi,
            "ao_nuoi": aonuoi,
            "canh_bao": logs,
            "tong_dien_tich": area
        },
        "khuvuc_details": khuvuc_details
    })