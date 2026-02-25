from flask import Blueprint, jsonify
from models import Transaction, Approval
from extensions import db
from services.audit_service import log_action

approval_bp = Blueprint("approval", __name__)

@approval_bp.route("/approve/<int:txn_id>/<approver>", methods=["POST"])
def approve_transaction(txn_id, approver):
    txn = Transaction.query.get_or_404(txn_id)

    approval = Approval(transaction_id=txn_id, approver=approver)
    db.session.add(approval)

    approvals = Approval.query.filter_by(transaction_id=txn_id).count()

    if approvals >= 2:
        txn.status = "READY_FOR_SIGNING"

    db.session.commit()

    log_action(txn_id, f"Approved by {approver}")

    return jsonify({"message": "Approved", "status": txn.status})
