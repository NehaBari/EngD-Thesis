from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session, joinedload

from app.database import get_db
from app.models.sprint1 import Order, OrderItem, MenuItem
from app.schemas.sprint1 import AddOrderItemRequest, OrderResponse

router = APIRouter(prefix="/orders", tags=["Orders"])


@router.post("/", response_model=OrderResponse)
def create_order(db: Session = Depends(get_db)):
    order = Order(order_status="Draft")
    db.add(order)
    db.commit()
    db.refresh(order)
    return order

# decorator
# Fast API know that this should run when 
# someone sends POST request to the URL

# receptionist
# listening to a post

@router.post("/{order_id}/items",response_model=OrderResponse)

def add_item_to_order(
    order_id:int,
    # add order item request is a class
    request:AddOrderItemRequest,
    db: Session = Depends(get_db)
):

    # find order
    order = db.query(Order).filter(Order.id == order_id).first()

    if not order:
        raise HTTPException(status_code=404, detail="Order not found")

    # Find the selected menu item
    menu_item = (
        db.query(MenuItem)
        .filter(MenuItem.id == request.menu_item_id)
        .first()

    )

    if not menu_item:
        raise HTTPException(status_code=404, detail="Menu item not found")
    
        # Check whether this menu item is already inside this order.
        # 
    existing_order_item = (
        db.query(OrderItem)
        .filter(
            OrderItem.order_id == order_id,
            OrderItem.menu_item_id == request.menu_item_id,
            OrderItem.allergen_flag == request.allergen_flag
        )
        .first()
    )

    if existing_order_item:
        # The item already exists, so increase its quantity.
        existing_order_item.quantity += request.quantity
    else:
        # The item already exist, so increase the quantity
        new_order_item = OrderItem(
            order_id = order_id,
            menu_item_id = request.menu_item_id,
            quantity=request.quantity,
            allergen_flag=request.allergen_flag
        )

        db.add(new_order_item)

    #save the quantity change or the  new order item
    db.commit()

    # return the completed updated order

    return(
        db.query(Order)
        # select * from Orders
        .options(
            # the number of items in the order
            joinedload(Order.items)
            # the actual menu items in the order and their details
            # ── OrderItem
            #quantity = 2
            #menu_item
            #name = "Margherita Pizza"
           #price = 12.50
            .joinedload(OrderItem.menu_item)
        )
        .filter(Order.id == order_id)
        .first()

    )

@router.get("/{order_id}", response_model=OrderResponse)
def get_order(order_id: int, db: Session = Depends(get_db)):
    order = (
        db.query(Order)
        .options(joinedload(Order.items).joinedload(OrderItem.menu_item))
        .filter(Order.id == order_id)
        .first()
    )

    if not order:
        raise HTTPException(status_code=404, detail="Order not found")

    return order