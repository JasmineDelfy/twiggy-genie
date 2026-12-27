from fastapi import APIRouter, Depends, HTTPException
from pydantic import BaseModel
from sqlalchemy.orm import Session

from database import get_db
from models import CartItem, Dish, Order, OrderItem
from auth import get_current_user

router = APIRouter(prefix="/orders", tags=["Orders"])


class OrderRequest(BaseModel):
    delivery_address: str


@router.post("/place")
def place_order(
    data: OrderRequest,
    db: Session = Depends(get_db),
    user=Depends(get_current_user)
):
    if not data.delivery_address.strip():
        raise HTTPException(
            status_code=400,
            detail="Delivery address is required"
        )

    cart_items = db.query(CartItem).filter(
        CartItem.user_id == user.id
    ).all()

    if not cart_items:
        raise HTTPException(
            status_code=400,
            detail="Your cart is empty"
        )

    total = 0
    order_details = []

    for item in cart_items:
        dish = db.query(Dish).filter(
            Dish.id == item.dish_id
        ).first()

        if not dish:
            raise HTTPException(
                status_code=404,
                detail=f"Dish {item.dish_id} not found"
            )

        subtotal = dish.price * item.quantity
        total += subtotal

        order_details.append({
            "dish_id": dish.id,
            "quantity": item.quantity,
            "price": dish.price
        })

    order = Order(
        user_id=user.id,
        total_amount=total,
        delivery_address=data.delivery_address,
        status="Placed"
    )

    db.add(order)
    db.flush()

    for detail in order_details:
        order_item = OrderItem(
            order_id=order.id,
            dish_id=detail["dish_id"],
            quantity=detail["quantity"],
            price=detail["price"]
        )
        db.add(order_item)

    for item in cart_items:
        db.delete(item)

    db.commit()

    return {
        "message": "Order placed successfully",
        "order_id": order.id,
        "total_amount": total,
        "status": "Placed"
    }
@router.get("/")
def get_my_orders(
    db: Session = Depends(get_db),
    user=Depends(get_current_user)
):
    orders = db.query(Order).filter(
        Order.user_id == user.id
    ).order_by(Order.id.desc()).all()

    result = []

    for order in orders:
        items = db.query(OrderItem).filter(
            OrderItem.order_id == order.id
        ).all()

        order_items = []

        for item in items:
            dish = db.query(Dish).filter(
                Dish.id == item.dish_id
            ).first()

            order_items.append({
                "dish": dish.name if dish else "Unavailable dish",
                "quantity": item.quantity,
                "price": item.price
            })

        result.append({
            "order_id": order.id,
            "total_amount": order.total_amount,
            "status": order.status,
            "delivery_address": order.delivery_address,
            "items": order_items
        })

    return {
        "orders": result,
        "count": len(result)
    }
@router.get("/{order_id}")
def get_order_details(
    order_id: int,
    db: Session = Depends(get_db),
    user=Depends(get_current_user)
):
    order = db.query(Order).filter(
        Order.id == order_id,
        Order.user_id == user.id
    ).first()

    if not order:
        raise HTTPException(
            status_code=404,
            detail="Order not found"
        )

    items = db.query(OrderItem).filter(
        OrderItem.order_id == order.id
    ).all()

    order_items = []

    for item in items:
        dish = db.query(Dish).filter(
            Dish.id == item.dish_id
        ).first()

        order_items.append({
            "dish": dish.name if dish else "Unavailable dish",
            "quantity": item.quantity,
            "price": item.price
        })

    return {
        "order_id": order.id,
        "total_amount": order.total_amount,
        "status": order.status,
        "delivery_address": order.delivery_address,
        "items": order_items
    }
@router.delete("/{order_id}/cancel")
def cancel_order(
    order_id: int,
    db: Session = Depends(get_db),
    user=Depends(get_current_user)
):
    order = db.query(Order).filter(
        Order.id == order_id,
        Order.user_id == user.id
    ).first()

    if not order:
        raise HTTPException(
            status_code=404,
            detail="Order not found"
        )

    if order.status != "Placed":
        raise HTTPException(
            status_code=400,
            detail="This order cannot be cancelled"
        )

    order.status = "Cancelled"
    db.commit()

    return {
        "message": "Order cancelled successfully",
        "order_id": order.id,
        "status": order.status
    }