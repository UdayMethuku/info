from flask import Blueprint, request, render_template, redirect, url_for
from flask_jwt_extended import create_access_token
from models.user_model import create_user, find_user_by_email
from werkzeug.security import check_password_hash

auth_bp = Blueprint("auth", __name__)

@auth_bp.route("/register", methods=["GET", "POST"])
def register():
    if request.method == "POST":
        create_user(
            request.form["name"],
            request.form["email"],
            request.form["password"],
            request.form["language"]
        )
        return redirect(url_for("auth.login"))
    return render_template("register.html")

@auth_bp.route("/login", methods=["GET", "POST"])
def login():
    if request.method == "POST":
        user = find_user_by_email(request.form["email"])
        if user and check_password_hash(user["password"], request.form["password"]):
            token = create_access_token(identity=str(user["_id"]))
            return redirect(url_for("dashboard.dashboard"))
    return render_template("login.html")