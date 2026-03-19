from flask import Flask
from flask_cors import CORS # <-- Add this import
from routes.khuvuc import khuvuc_bp
from routes.aonuoi import aonuoi_bp
from routes.sensor import sensor_bp
from routes.control import control_bp

app = Flask(__name__)
CORS(app) # <-- Add this to allow frontend connections

app.register_blueprint(khuvuc_bp, url_prefix="/api/khuvuc")
app.register_blueprint(aonuoi_bp, url_prefix="/api/aonuoi")
app.register_blueprint(sensor_bp, url_prefix="/api/sensor")
app.register_blueprint(control_bp, url_prefix="/api/control")

if __name__ == "__main__":
    app.run(debug=True)