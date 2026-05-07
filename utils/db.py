import os
from pymongo import MongoClient
from pymongo.errors import ConnectionFailure
from dotenv import load_dotenv

load_dotenv()

_client = None
_db = None

def get_client():
    global _client
    if _client is None:
        mongo_uri = os.getenv("MONGO_URI")
        if not mongo_uri:
            raise ValueError("MONGO_URI not found in .env file")
        _client = MongoClient(mongo_uri, serverSelectionTimeoutMS=5000)
        # Test connection
        _client.admin.command("ping")
        print("[DB] Connected to MongoDB Atlas")
    return _client

def get_db():
    global _db
    if _db is None:
        client = get_client()
        db_name = os.getenv("DB_NAME", "finance_assistant")
        _db = client[db_name]
    return _db

def close_connection():
    global _client, _db
    if _client:
        _client.close()
        _client = None
        _db = None
        print("[DB] Connection closed")
