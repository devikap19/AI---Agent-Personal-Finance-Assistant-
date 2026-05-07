from pydantic import BaseModel, EmailStr, Field
from typing import Optional, Literal
from datetime import datetime


# ── User ──────────────────────────────────────────────────────────────────────

class UserCreate(BaseModel):
    name: str
    email: str
    password: str
    income: float = 0.0
    balance: float = 0.0


class UserInDB(BaseModel):
    name: str
    email: str
    password_hash: str
    income: float = 0.0
    balance: float = 0.0
    created_at: datetime = Field(default_factory=datetime.utcnow)


class UserPublic(BaseModel):
    """What gets returned to the frontend — no password hash."""
    id: str
    name: str
    email: str
    income: float
    balance: float


# ── Transaction ───────────────────────────────────────────────────────────────

CATEGORIES = Literal["food", "transport", "entertainment", "bills", "other"]
INPUT_METHODS = Literal["manual", "sms", "ocr", "simulated"]


class TransactionCreate(BaseModel):
    user_id: str
    amount: float
    category: CATEGORIES
    merchant: str = "unknown"
    date: datetime = Field(default_factory=datetime.utcnow)
    input_method: INPUT_METHODS = "manual"
    is_suspicious: bool = False
    is_subscription: bool = False
    note: str = ""


class TransactionInDB(TransactionCreate):
    pass


class TransactionPublic(BaseModel):
    id: str
    amount: float
    category: str
    merchant: str
    date: datetime
    input_method: str
    is_suspicious: bool
    is_subscription: bool
    note: str


# ── Goal ─────────────────────────────────────────────────────────────────────

class GoalCreate(BaseModel):
    user_id: str
    title: str
    target_amount: float
    saved_amount: float = 0.0
    deadline: Optional[datetime] = None


class GoalInDB(GoalCreate):
    created_at: datetime = Field(default_factory=datetime.utcnow)


# ── Budget ────────────────────────────────────────────────────────────────────

class BudgetLimits(BaseModel):
    food: float = 3000.0
    transport: float = 2000.0
    entertainment: float = 1500.0
    bills: float = 2000.0
    other: float = 1000.0


class BudgetCreate(BaseModel):
    user_id: str
    month: str            # format: "YYYY-MM"
    limits: BudgetLimits = Field(default_factory=BudgetLimits)


class BudgetInDB(BudgetCreate):
    updated_at: datetime = Field(default_factory=datetime.utcnow)
