from flask import Blueprint, jsonify
from models import Transaction
from extensions import db
from utils.crypto import sign_transaction
from services.audit_service import log_action

signing_bp = Blueprint("signing", __name__)

@signing_bp.route("/sign/<int:txn_id>", methods=["POST"])
def sign(txn_id):
    txn = Transaction.query.get_or_404(txn_id)

    if txn.status != "READY_FOR_SIGNING":
        return jsonify({"error": "Not ready for signing"}), 400

    txn.signature = sign_transaction(txn.id, txn.amount)
    txn.status = "SIGNED"

    db.session.commit()

    log_action(txn_id, "Transaction signed")

    return jsonify({"message": "Transaction signed", "signature": txn.signature})
