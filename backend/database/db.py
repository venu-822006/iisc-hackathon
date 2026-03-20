import os
from motor.motor_asyncio import AsyncIOMotorClient
from dotenv import load_dotenv

load_dotenv()

MONGO_URI = os.getenv("MONGO_URI", "mongodb://localhost:27017/onboarding_engine")

class DataBase:
    client: AsyncIOMotorClient = None
    db = None

db = DataBase()

async def connect_to_mongo():
    db.client = AsyncIOMotorClient(MONGO_URI)
    db.db = db.client.get_database("onboarding_engine")

async def close_mongo_connection():
    if db.client:
        db.client.close()

def get_database():
    return db.db
