from typing import Optional, List
from sqlmodel import SQLModel


class UserCreate(SQLModel):
	name: str
	email: Optional[str] = None
	phone: Optional[str] = None


class VendorCreate(SQLModel):
	name: str
	category: str


class ItemCreate(SQLModel):
	vendor_id: int
	name: str
	description: Optional[str] = None
	price: float
	category: Optional[str] = None


class OrderCreate(SQLModel):
	user_id: int
	vendor_id: int
	item_ids: List[int]


class DeliveryCreate(SQLModel):
	order_id: int
	courier_name: Optional[str] = None
	eta_minutes: Optional[int] = None