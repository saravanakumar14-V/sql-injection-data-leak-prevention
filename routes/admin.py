from flask import Blueprint, render_template
from database.models import AttackLog

admin_bp = Blueprint("admin", __name__)


@admin_bp.route("/attacks")
def attacks():

    attacks = AttackLog.query.order_by(
        AttackLog.created_at.desc()
    ).all()

    return render_template(
        "attacks.html",
        attacks=attacks
    )


@admin_bp.route("/analytics")
def analytics():

    return render_template("analytics.html")


@admin_bp.route("/settings")
def settings():

    return render_template("settings.html")