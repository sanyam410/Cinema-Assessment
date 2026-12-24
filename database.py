
from pymongo import MongoClient

# Connect to local MongoDB
client = MongoClient("mongodb://localhost:27017/")

# Select database
db = client["cinema_assessment"]

# Select collections
questions_collection = db["questions"]
attempts_collection = db["attempts"]

# Verify connection
try:
    client.admin.command("ping")
    print("MongoDB connected successfully!")
except Exception as e:
    print("MongoDB connection failed:", e)
