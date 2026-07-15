from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from sqlalchemy import case, func
from app.database import get_db
from app.models.sprint1 import ExperimentEvent
from app.schemas.sprint1 import (
    ExperimentEventCreate,
    ExperimentEventResponse,
)



router = APIRouter(
    prefix="/experiments",
    tags=["Experiments"],
)


@router.post(
    "/events",
    response_model=ExperimentEventResponse,
)
def create_experiment_event(
    request: ExperimentEventCreate,
    db: Session = Depends(get_db),
):
    # Only the known experiment variants are accepted.
    if request.variant not in {"A", "B"}:
        raise HTTPException(
            status_code=400,
            detail="Variant must be A or B",
        )

    event = ExperimentEvent(
        visitor_id=request.visitor_id,
        experiment_name=request.experiment_name,
        variant=request.variant,
        event_name=request.event_name,
        order_id=request.order_id,
        menu_item_id=request.menu_item_id,
        event_value=request.event_value,
    )

    db.add(event)
    db.commit()
    db.refresh(event)

    return event

@router.get(
    "/events",
    response_model=list[ExperimentEventResponse],
)

def get_experiment_events(
    db: Session = Depends(get_db),
):

    return db.query(ExperimentEvent).all()

@router.get("/summary")
def get_experiment_summary(
    db: Session = Depends(get_db),
):
    results = (
        db.query(
            ExperimentEvent.visitor_id,
            ExperimentEvent.variant,

            func.sum(
                case(
                    (
                        ExperimentEvent.event_name == "item_added",
                        ExperimentEvent.event_value,
                    ),
                    else_=0,
                )
            ).label("items_added"),

            func.max(
                case(
                    (
                        ExperimentEvent.event_name == "order_completed",
                        1,
                    ),
                    else_=0,
                )
            ).label("completed"),

            func.max(
                case(
                    (
                        ExperimentEvent.event_name == "order_completed",
                        ExperimentEvent.event_value,
                    ),
                    else_=0,
                )
            ).label("order_value"),
        )
        .group_by(
            ExperimentEvent.visitor_id,
            ExperimentEvent.variant,
        )
        .all()
    )

    return [
        {
            "visitor_id": row.visitor_id,
            "variant": row.variant,
            "items_added": row.items_added or 0,
            "completed": bool(row.completed),
            "order_value": row.order_value or 0,
        }
        for row in results
    ]