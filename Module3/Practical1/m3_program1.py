import subprocess
import time
import json
from pymongo import MongoClient

subprocess.run(["sudo", "service", "mongod", "start"], stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
time.sleep(1)

client = MongoClient("mongodb://localhost:27017/", serverSelectionTimeoutMS=5000)
db = client["library_db"]
books = db["Books"]

books.delete_many({})

sample_books = [
    {"book_id": "B101", "title": "Designing Data-Intensive Applications", "author": "Martin Kleppmann", "genre": "Data Systems", "copies": 4, "available": True},
    {"book_id": "B102", "title": "Hadoop: The Definitive Guide", "author": "Tom White", "genre": "Big Data", "copies": 3, "available": True},
    {"book_id": "B103", "title": "Learning Spark", "author": "Jules S. Damji", "genre": "Big Data", "copies": 2, "available": True},
    {"book_id": "B104", "title": "MongoDB: The Definitive Guide", "author": "Shannon Bradshaw", "genre": "Databases", "copies": 5, "available": True},
    {"book_id": "B105", "title": "Operating System Concepts", "author": "Abraham Silberschatz", "genre": "Systems", "copies": 1, "available": True},
]

books.insert_many(sample_books)

# Issue 1 copy of B105 and update availability if 0 left
books.update_one({"book_id": "B105", "copies": {"$gt": 0}}, {"$inc": {"copies": -1}})
books.update_one({"book_id": "B105", "copies": 0}, {"$set": {"available": False}})

big_data_books = list(books.find({"genre": "Big Data"}, {"_id": 0}))
genre_summary = list(books.aggregate([
    {"$group": {"_id": "$genre", "total_titles": {"$sum": 1}, "total_copies": {"$sum": "$copies"}}},
    {"$sort": {"total_copies": -1}}
]))
all_books = list(books.find({}, {"_id": 0}).sort("book_id", 1))

print("=== Library Management System (library_db.Books) ===")
print("\nAll Books:")
print(json.dumps(all_books, indent=2))

print("\nBig Data Genre Books:")
print(json.dumps(big_data_books, indent=2))

print("\nCopies Summary by Genre:")
print(json.dumps(genre_summary, indent=2))

with open("library_report.txt", "w") as f:
    f.write("Library Management System Report (library_db.Books)\n")
    f.write(f"Total book titles: {len(all_books)}\n\n")
    f.write("All Books:\n" + json.dumps(all_books, indent=2) + "\n\n")
    f.write("Genre Summary:\n" + json.dumps(genre_summary, indent=2) + "\n")

client.close()
print("\nSaved report to library_report.txt")
print("Chapter 6 (Library Management System) completed successfully!")
