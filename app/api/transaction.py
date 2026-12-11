from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session

from app.database import get_db
from app.schemas.transaction import (
    TransactionCreate,
    TransactionResponse
)
from app.services import transaction_service

router = APIRouter(
    prefix="/transactions",
    tags=["Transactions"]
)


@router.post("/", response_model=TransactionResponse)
def create_transaction(
    transaction: TransactionCreate,
    db: Session = Depends(get_db)
):
    new_transaction = transaction_service.create_transaction(transaction, db)

    return new_transaction

@router.get("/", response_model=list[TransactionResponse])
def get_transactions(
    db: Session = Depends(get_db)
):
    transaction = transaction_service.get_transactions(db)
    return transaction

@router.get("/{transaction_id}", response_model=TransactionResponse)
def get_transaction(
    transaction_id: int,
    db: Session = Depends(get_db)
):
    transaction = transaction_service.get_transaction(transaction_id, db)

    if transaction is None:
        raise HTTPException(
                        status_code=404,
                        detail="Transaction not found"
                    )
    return transaction

@router.put("/{transaction_id}", response_model=TransactionResponse)
def update_transaction(
    transaction_id: int,
    updated_data: TransactionCreate,
    db: Session = Depends(get_db)
):
    transaction = transaction_service.update_transaction(transaction_id, updated_data, db)

    if transaction is None:
        raise HTTPException(
                        status_code=404,
                        detail="Transaction not found"
                    )
    return transaction

@router.delete("/{transaction_id}")
def delete_transaction(
    transaction_id: int,
    db: Session = Depends(get_db)
):
    successful_delete = transaction_service.delete_transaction(transaction_id, db)

    if successful_delete == False:
        raise HTTPException(
                        status_code=404,
                        detail="Transaction not found"
                    )
    else:
        return {
            "message": "Transaction has been successfully deleted"
        }