from flask import Blueprint, request, jsonify
from models import Transaction
from extensions import db
from services.audit_service import log_action

transaction_bp = Blueprint("transaction", __name__)

@transaction_bp.route("/transactions", methods=["POST"])
def create_transaction():
    # Safely read JSON (prevents 415 error)
    data = request.get_json(silent=True)

    if not data:
        return jsonify({"error": "Request must be JSON"}), 400

    amount = data.get("amount")
    description = data.get("description")

    if amount is None or description is None:
        return jsonify({"error": "amount and description required"}), 400

    txn = Transaction(amount=amount, description=description)
    db.session.add(txn)
    db.session.commit()

    log_action(txn.id, "Transaction created")


    return jsonify({
        "message": "Transaction created",
        "id": txn.id,
        "status": txn.status
    })


from models import AuditLog

@transaction_bp.route("/logs/<int:txn_id>", methods=["GET"])
def get_logs(txn_id):
    logs = AuditLog.query.filter_by(transaction_id=txn_id).all()

    result = []
    for log in logs:
        result.append({
            "action": log.action,
            "timestamp": log.timestamp.strftime("%Y-%m-%d %H:%M:%S")
        })

    return jsonify(result)
