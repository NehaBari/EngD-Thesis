from fastapi import FastAPI

from app.database import Base, engine
from app.models import sprint1
from app.routers import menu, orders, experiment
from app.seed import seed_menu_items # import the seed function
from fastapi.middleware.cors import CORSMiddleware

app = FastAPI(title="Smart Waiter")

app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:5173"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)
# create all database tables
Base.metadata.create_all(bind=engine)

# populate the database with default menu items
seed_menu_items()

app.include_router(menu.router)
app.include_router(orders.router)
app.include_router(experiment.router)



@app.get("/")
def home():
    return {"message": "Smart Waiter Backend"}