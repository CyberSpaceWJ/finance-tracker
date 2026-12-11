from datetime import date
from typing import Literal

from pydantic import BaseModel, Field, ConfigDict


class TransactionCreate(BaseModel):
    title: str
    amount: float = Field(gt=0)
    transaction_type: Literal["income", "expense"]
    category: str
    transaction_date: date


class TransactionResponse(TransactionCreate):
    id: int

    model_config = ConfigDict(from_attributes=True)