import hashlib

def sign_transaction(transaction_id, amount, secret="BANK_PRIVATE_KEY"):
    data = f"{transaction_id}:{amount}:{secret}"
    return hashlib.sha256(data.encode()).hexdigest()
