from pymongo import MongoClient

from app.config import MONGODB_DB_NAME, MONGODB_URI

_client = None


def get_client():
    global _client
    if _client is None:
        _client = MongoClient(MONGODB_URI, serverSelectionTimeoutMS=3000)
    return _client


def get_db():
    return get_client()[MONGODB_DB_NAME]


def close_client():
    global _client
    if _client is not None:
        _client.close()
        _client = None
