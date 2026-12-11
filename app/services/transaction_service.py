from sqlalchemy.orm import Session
from fastapi import HTTPException

from app.models.transaction import Transaction
from app.schemas.transaction import TransactionCreate


# Create a new transaction
def create_transaction(
    transaction: TransactionCreate,
    db: Session
):
    new_transaction = Transaction(
        title=transaction.title,
        amount=transaction.amount,
        transaction_type=transaction.transaction_type,
        category=transaction.category,
        transaction_date=transaction.transaction_date
    )

    db.add(new_transaction)
    db.commit()
    db.refresh(new_transaction)

    return new_transaction


#Get every transaction
def get_transactions(
    db: Session
):
    transactions = db.query(Transaction).all()
    return transactions

#Get based on ID
def get_transaction(
        id: int,
        db: Session
):
    transaction = db.query(Transaction).filter(
        Transaction.id == id
    ).first()

    if transaction is None:
        return None
    
    return transaction

#Update transaction
def update_transaction(
    transaction_id: int,
    updated_data: TransactionCreate,
    db: Session
):
    transaction = db.query(Transaction).filter(
        Transaction.id == transaction_id
    ).first()

    if transaction is None:
        return None

    transaction.title = updated_data.title
    transaction.amount = updated_data.amount
    transaction.transaction_type = updated_data.transaction_type
    transaction.category = updated_data.category
    transaction.transaction_date = updated_data.transaction_date

    db.commit()
    db.refresh(transaction)

    return transaction

#Delete transaction
def delete_transaction(
    transaction_id: int,
    db: Session
):
    transaction = db.query(Transaction).filter(
        Transaction.id == transaction_id
    ).first()

    if transaction is None:
        return False

    db.delete(transaction)
    db.commit()

    return True