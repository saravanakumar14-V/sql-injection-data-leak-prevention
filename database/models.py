from datetime import datetime
from database.db import db


class User(db.Model):
    __tablename__ = "users"

    id = db.Column(db.Integer, primary_key=True)

    username = db.Column(
        db.String(50),
        unique=True,
        nullable=False
    )

    email = db.Column(
        db.String(120),
        unique=True,
        nullable=False
    )

    password_hash = db.Column(
        db.String(255),
        nullable=False
    )

    capability_code = db.Column(
        db.String(100),
        unique=True,
        nullable=False
    )

    role = db.Column(
        db.String(20),
        default="user"
    )

    is_active = db.Column(
        db.Boolean,
        default=True
    )

    created_at = db.Column(
        db.DateTime,
        default=datetime.utcnow
    )

    updated_at = db.Column(
        db.DateTime,
        default=datetime.utcnow,
        onupdate=datetime.utcnow
    )

    def __repr__(self):
        return f"<User {self.username}>"



class AttackLog(db.Model):

    id = db.Column(db.Integer, primary_key=True)

    ip_address = db.Column(db.String(100), nullable=False)

    endpoint = db.Column(db.String(100), nullable=False)

    payload = db.Column(db.Text, nullable=False)

    status = db.Column(db.String(30), nullable=False)

    created_at = db.Column(db.DateTime, default=datetime.utcnow)