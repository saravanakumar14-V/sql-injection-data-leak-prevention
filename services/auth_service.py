from database.models import User
from database.db import db
from security.password_utils import hash_password, check_password
from security.capability import generate_capability_code
from security.aes import encrypt_data
from flask_jwt_extended import create_access_token


def register_user(username, email, password):
    """
    Register a new user.
    """

    # Check if username already exists
    if User.query.filter_by(username=username).first():
        return {"error": "Username already exists"}, 400

    # Encrypt email before storing
    encrypted_email = encrypt_data(email)

    # NOTE:
    # Duplicate email checking on encrypted values is not reliable with Fernet,
    # because each encryption produces a different ciphertext.
    # We'll improve this later using SHA-256 hashing.

    user = User(
        username=username,
        email=encrypted_email,
        password_hash=hash_password(password),
        capability_code=generate_capability_code(),
        role="user"
    )

    db.session.add(user)
    db.session.commit()

    return {
        "message": "User registered successfully"
    }, 201


def login_user(username, password):
    """
    Authenticate user and generate JWT.
    """

    user = User.query.filter_by(username=username).first()

    if not user:
        return {"error": "Invalid username or password"}, 401

    if not check_password(password, user.password_hash):
        return {"error": "Invalid username or password"}, 401

    access_token = create_access_token(
        identity=user.username
    )

    return {
        "message": "Login successful",
        "token": access_token
    }, 200