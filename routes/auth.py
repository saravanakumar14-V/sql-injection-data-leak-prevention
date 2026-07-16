from flask import Blueprint, request, jsonify
from services.auth_service import register_user, login_user
from database.db import db
from database.models import AttackLog

auth_bp = Blueprint("auth", __name__)


# Common SQL Injection Payloads
SQL_PATTERNS = [
    "'",
    "--",
    ";",
    "/*",
    "*/",
    "union",
    "select",
    "insert",
    "delete",
    "drop",
    "update",
    "or 1=1",
    "xp_",
    "exec",
]


def detect_sql_injection(data):

    text = " ".join(str(v).lower() for v in data.values())

    for pattern in SQL_PATTERNS:
        if pattern in text:

            attack = AttackLog(
                ip_address=request.remote_addr,
                endpoint=request.path,
                payload=text,
                status="Blocked"
            )

            db.session.add(attack)
            db.session.commit()

            return True

    return False


@auth_bp.route("/register", methods=["POST"])
def register():

    data = request.get_json()

    if detect_sql_injection(data):
        return jsonify({
            "error": "SQL Injection Detected!"
        }), 403

    username = data.get("username")
    email = data.get("email")
    password = data.get("password")

    if not username or not email or not password:
        return jsonify({"error": "All fields are required"}), 400

    if len(password) < 8:
        return jsonify({"error": "Password must be at least 8 characters"}), 400

    response, status = register_user(
        username,
        email,
        password
    )

    return jsonify(response), status


@auth_bp.route("/login", methods=["POST"])
def login():

    data = request.get_json()

    if detect_sql_injection(data):
        return jsonify({
            "error": "SQL Injection Detected!"
        }), 403

    username = data.get("username")
    password = data.get("password")

    response, status = login_user(
        username,
        password
    )

    return jsonify(response), status