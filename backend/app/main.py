from fastapi import FastAPI
from app.core.database import engine, Base
from app.models import inventory 
from app.api import inventory as inventory_api
from fastapi.middleware.cors import CORSMiddleware
from app.api import recipes as recipes_api
from contextlib import asynccontextmanager
from app.core.scheduler import start_scheduler

# This code reads the models then creates tables in PostgreSQL

Base.metadata.create_all(bind = engine)

@asynccontextmanager

async def lifespan(app: FastAPI) : 
    # Starting scheduler when opening the server (These parts will be automated before sending it to cloud)
    start_scheduler()
    yield
    # TODO : I will complete this part this part is about the task that after closing database


# Starting up API

app = FastAPI(
    title = "Ecopantry API",
    description= "Backend Service",
    version= "1.0.0",
    lifespan=lifespan
)

app.add_middleware(
    CORSMiddleware, 
    allow_origins = ["*"],
    allow_credentials = True,
    allow_methods = ["*"],
    allow_headers = ["*"],
)


app.include_router(inventory_api.router, prefix = "/api/inventory", tags = ["Inventory"])

app.include_router(recipes_api.router, prefix = "/api/recipes", tags = ["Recipes"])

@app.get("/") 

def read_root():
    return {"message": "Ecopantry API is working well."}

