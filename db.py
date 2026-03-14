from pymongo import MongoClient

client = MongoClient("mongodb://localhost:27017/")
db = client["ai_tutor"]

users = db.users
performance = db.performance
feedback = db.feedback
