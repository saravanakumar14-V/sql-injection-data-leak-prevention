from flask import Flask
from config import Config
from database.db import db
from database.models import User, AttackLog
from security.password_utils import bcrypt
from routes.auth import auth_bp
from flask_jwt_extended import JWTManager
from routes.user import user_bp
from routes.admin import admin_bp
from flask import render_template


app = Flask(__name__)
app.config.from_object(Config)

db.init_app(app)
bcrypt.init_app(app)
jwt = JWTManager(app)

# Register Blueprints
app.register_blueprint(auth_bp)
app.register_blueprint(user_bp)
app.register_blueprint(admin_bp)

@app.route("/")
def home():
    return "SQL Injection Prevention System is Running!"

@app.route("/dashboard")
def dashboard():

    total_users = User.query.count()

    total_attacks = AttackLog.query.count()

    blocked_attacks = AttackLog.query.filter_by(
        status="Blocked"
    ).count()

    recent_attacks = AttackLog.query.order_by(
        AttackLog.created_at.desc()
    ).limit(10).all()

    latest_users = User.query.order_by(
        User.id.desc()
    ).limit(5).all()

    return render_template(
        "dashboard.html",
        total_users=total_users,
        total_attacks=total_attacks,
        blocked_attacks=blocked_attacks,
        recent_attacks=recent_attacks,
        latest_users=latest_users
    )
@app.route("/register-page")
def register_page():
    return render_template("register.html")


@app.route("/login-page")
def login_page():
    return render_template("login.html")

if __name__ == "__main__":
    with app.app_context():
        db.create_all()

    app.run(debug=False)
