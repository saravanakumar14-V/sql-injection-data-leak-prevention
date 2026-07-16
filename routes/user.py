from flask import Blueprint, render_template
from database.models import User

user_bp = Blueprint("user", __name__)


@user_bp.route("/users")
def users():

    users = User.query.all()

    return render_template(
        "users.html",
        users=users
    )