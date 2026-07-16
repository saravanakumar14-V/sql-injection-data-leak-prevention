from database.db import db
from database.models import AttackLog


def log_attack(ip_address, endpoint, payload, attack_type, status):

    attack = AttackLog(
        ip_address=ip_address,
        endpoint=endpoint,
        payload=payload,
        attack_type=attack_type,
        status=status
    )

    db.session.add(attack)
    db.session.commit()