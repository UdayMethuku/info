from flask import Blueprint, render_template, request, current_app
import os

dashboard_bp = Blueprint("dashboard", __name__)

@dashboard_bp.route("/dashboard")
def dashboard():
    return render_template("dashboard.html")

@dashboard_bp.route("/dashboard/upload", methods=["POST"])
def upload_file():
    file = request.files["file"]
    path = os.path.join(current_app.config["UPLOAD_FOLDER"], file.filename)
    file.save(path)
    return "File uploaded successfully"