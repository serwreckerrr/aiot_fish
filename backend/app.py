# backend/app.py
from flask import Flask
from flask_cors import CORS
from routes.khuvuc import khuvuc_bp
from routes.aonuoi import aonuoi_bp
from routes.sensor import sensor_bp
from routes.control import control_bp
from routes.auth import auth_bp           
from routes.dashboard import dashboard_bp
from routes.log import log_bp
from routes.user import user_bp   
from routes.schedule import schedule_bp   

app = Flask(__name__)
CORS(app)

# Đăng ký các blueprint
app.register_blueprint(khuvuc_bp, url_prefix="/api/khuvuc")
app.register_blueprint(aonuoi_bp, url_prefix="/api/aonuoi")
app.register_blueprint(sensor_bp, url_prefix="/api/sensor")
app.register_blueprint(control_bp, url_prefix="/api/control")
app.register_blueprint(auth_bp, url_prefix="/api/auth")           
app.register_blueprint(dashboard_bp, url_prefix="/api/dashboard") 
app.register_blueprint(log_bp, url_prefix="/api/logs")
app.register_blueprint(user_bp, url_prefix="/api/users")
app.register_blueprint(schedule_bp, url_prefix="/api/schedules")

if __name__ == "__main__":
    app.run(debug=True)