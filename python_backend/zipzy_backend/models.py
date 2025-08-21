from typing import Optional
from datetime import datetime
from sqlmodel import SQLModel, Field


class User(SQLModel, table=True):
	id: Optional[int] = Field(default=None, primary_key=True)
	name: str
	email: Optional[str] = None
	phone: Optional[str] = None
	created_at: datetime = Field(default_factory=datetime.utcnow)


class Vendor(SQLModel, table=True):
	id: Optional[int] = Field(default=None, primary_key=True)
	name: str
	category: str
	active: bool = True
	created_at: datetime = Field(default_factory=datetime.utcnow)


class Item(SQLModel, table=True):
	id: Optional[int] = Field(default=None, primary_key=True)
	vendor_id: int
	name: str
	description: Optional[str] = None
	price: float
	available: bool = True
	category: Optional[str] = None
	created_at: datetime = Field(default_factory=datetime.utcnow)


class Order(SQLModel, table=True):
	id: Optional[int] = Field(default=None, primary_key=True)
	user_id: int
	vendor_id: int
	status: str = "pending"
	total_amount: float = 0.0
	created_at: datetime = Field(default_factory=datetime.utcnow)


class Delivery(SQLModel, table=True):
	id: Optional[int] = Field(default=None, primary_key=True)
	order_id: int
	courier_name: Optional[str] = None
	eta_minutes: Optional[int] = None
	status: str = "assigned"
	created_at: datetime = Field(default_factory=datetime.utcnow)