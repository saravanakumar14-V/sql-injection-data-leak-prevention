from cryptography.fernet import Fernet
from config import Config

cipher = Fernet(Config.AES_KEY.encode())


def encrypt_data(data):
    return cipher.encrypt(data.encode()).decode()


def decrypt_data(encrypted_data):
    return cipher.decrypt(encrypted_data.encode()).decode()