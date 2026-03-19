from flask import Blueprint, request

control_bp = Blueprint("control", __name__)

# simple memory queue (demo)
commands = []

@control_bp.route("", methods=["POST"])
def send_command():
    data = request.json
    commands.append(data)
    return {"status": "queued"}

@control_bp.route("", methods=["GET"])
def get_commands():
    return {"commands": commands}


#chưa bt làm