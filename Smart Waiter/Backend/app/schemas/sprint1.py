from pydantic import BaseModel
from datetime import datetime
from typing import List
from typing import Optional


class MenuItemResponse(BaseModel):
    id: int
    name: str
    category: str
    price: float

    class Config:
        from_attributes = True


class AddOrderItemRequest(BaseModel):
    menu_item_id: int
    quantity: int = 1
    allergen_flag: bool = False


class OrderItemResponse(BaseModel):
    id: int
    menu_item_id: int
    quantity: int
    allergen_flag: bool
    menu_item: MenuItemResponse

    class Config:
        from_attributes = True


class OrderResponse(BaseModel):
    id: int
    order_status: str
    created_time: datetime
    items: List[OrderItemResponse] = []

    class Config:
        from_attributes = True

class ExperimentEventCreate(BaseModel):
    visitor_id: str
    experiment_name: str
    variant: str
    event_name: str
    order_id: Optional[int] = None
    menu_item_id: Optional[int] = None
    event_value: Optional[float] = None


class ExperimentEventResponse(ExperimentEventCreate):
    id: int
    event_time: datetime

    class Config:
        from_attributes = True