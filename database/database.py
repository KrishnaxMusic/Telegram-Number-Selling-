# MongoDB connection helper.
# Install/configure MONGO_DB_URI in the hosting environment before use.
from motor.motor_asyncio import AsyncIOMotorClient
from config import MONGO_DB_URI

mongo_client = AsyncIOMotorClient(MONGO_DB_URI) if MONGO_DB_URI else None
db = mongo_client["telegram_number_selling"] if mongo_client else None
