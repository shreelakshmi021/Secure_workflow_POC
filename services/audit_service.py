from models import AuditLog
from extensions import db

def log_action(txn_id, action):
    # get previous log to chain hashes
    prev = AuditLog.query.order_by(AuditLog.id.desc()).first()
    prev_hash = prev.hash if prev else "0"

    log = AuditLog(
        transaction_id=txn_id,
        action=action,
        prev_hash=prev_hash
    )

    log.hash = log.generate_hash()

    db.session.add(log)
    db.session.commit()
