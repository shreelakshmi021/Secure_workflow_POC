from extensions import db
from datetime import datetime
import hashlib

class Transaction(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    amount = db.Column(db.Float, nullable=False)
    description = db.Column(db.String(200))
    status = db.Column(db.String(50), default="PENDING")
    signature = db.Column(db.String(256))
    created_at = db.Column(db.DateTime, default=datetime.utcnow)

class Approval(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    transaction_id = db.Column(db.Integer, db.ForeignKey('transaction.id'))
    approver = db.Column(db.String(50))
    approved_at = db.Column(db.DateTime, default=datetime.utcnow)

class AuditLog(db.Model):
    id = db.Column(db.Integer, primary_key=True)

    transaction_id = db.Column(db.Integer, db.ForeignKey('transaction.id'))

    action = db.Column(db.String(200))
    timestamp = db.Column(db.DateTime, default=datetime.utcnow)

    hash = db.Column(db.String(256))
    prev_hash = db.Column(db.String(256))

    def generate_hash(self):
        content = f"{self.transaction_id}{self.action}{self.timestamp}{self.prev_hash}"
        return hashlib.sha256(content.encode()).hexdigest()
