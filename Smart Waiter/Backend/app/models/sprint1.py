from sqlalchemy import Column, Integer, String, Float, Boolean, DateTime, ForeignKey
from sqlalchemy.orm import relationship
from datetime import datetime
from datetime import datetime, timezone
from app.database import Base
from datetime import datetime, timezone



class MenuItem(Base):
    __tablename__ = "menu_items"

    id = Column(Integer, primary_key=True, index=True)
    name = Column(String, nullable=False)
    category = Column(String, nullable=False)
    price = Column(Float, nullable=False)

    order_items = relationship("OrderItem", back_populates="menu_item")


class Order(Base):
    __tablename__ = "orders"

    id = Column(Integer, primary_key=True, index=True)
    order_status = Column(String, default="Draft")
    created_time = Column(DateTime, default=datetime.utcnow)

    items = relationship("OrderItem", back_populates="order")


class OrderItem(Base):
    __tablename__ = "order_items"

    id = Column(Integer, primary_key=True, index=True)
    order_id = Column(Integer, ForeignKey("orders.id"))
    menu_item_id = Column(Integer, ForeignKey("menu_items.id"))
    quantity = Column(Integer, default=1)
    allergen_flag = Column(Boolean, default=False)

    order = relationship("Order", back_populates="items")
    menu_item = relationship("MenuItem", back_populates="order_items")


class ExperimentEvent(Base):
    __tablename__ = "experiment_events"

    # Unique database identifier for this event.
    id = Column(Integer, primary_key=True, index=True)

    # Identifies the browser or simulated visitor.
    visitor_id = Column(String, nullable=False, index=True)

    # Name of the experiment being conducted.
    experiment_name = Column(String, nullable=False)

    # The assigned experiment condition: A or B.
    variant = Column(String, nullable=False)

    # What happened, for example:
    # experiment_exposed, item_added, or order_completed.
    event_name = Column(String, nullable=False)

    # The related order, when an order exists.
    order_id = Column(
        Integer,
        ForeignKey("orders.id"),
        nullable=True,
    )

    # Optional related menu item.
    menu_item_id = Column(
        Integer,
        ForeignKey("menu_items.id"),
        nullable=True,
    )

    # Optional numerical information.
    # For example quantity, elapsed seconds, or order value.
    event_value = Column(Float, nullable=True)

    # Time at which the event occurred.
    event_time = Column(
        DateTime(timezone=True),
        default=lambda: datetime.now(timezone.utc),
        nullable=False,
    )

from pydantic import BaseModel

class MenuItemResponse(BaseModel):
    id: int
    name: str
    price: float


class OrderItemResponse(BaseModel):
    id: int
    quantity: int


class OrderResponse(BaseModel):
    id: int
    order_status: str
    items: list[OrderItemResponse]

