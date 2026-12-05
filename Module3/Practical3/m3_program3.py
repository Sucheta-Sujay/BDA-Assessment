import subprocess
import time
import json
from pymongo import MongoClient

subprocess.run(["sudo", "service", "mongod", "start"], stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
time.sleep(1)

client = MongoClient("mongodb://localhost:27017/", serverSelectionTimeoutMS=5000)
db = client["ecommerce_db"]
products = db["products"]

products.delete_many({})

catalog_items = [
    {
        "sku": "ELEC-101",
        "name": "Mechanical Wireless Keyboard",
        "category": "Electronics",
        "price": 4499,
        "stock": 25,
        "attributes": {"layout": "75%", "switches": "Tactile Brown", "connectivity": "USB-C / Bluetooth"},
    },
    {
        "sku": "ELEC-102",
        "name": "27-inch IPS QHD Monitor",
        "category": "Electronics",
        "price": 18999,
        "stock": 12,
        "attributes": {"resolution": "2560x1440", "refresh_rate": "165Hz", "panel": "IPS"},
    },
    {
        "sku": "APPR-201",
        "name": "Cotton Handloom Kurta",
        "category": "Apparel",
        "price": 1299,
        "stock": 40,
        "attributes": {"fabric": "Pure Cotton", "sizes": ["S", "M", "L", "XL"], "weave": "Handloom"},
    },
    {
        "sku": "APPR-202",
        "name": "Classic Denim Jacket",
        "category": "Apparel",
        "price": 2599,
        "stock": 18,
        "attributes": {"fabric": "12oz Denim", "sizes": ["M", "L"], "fit": "Relaxed"},
    },
    {
        "sku": "HOME-301",
        "name": "Pour-Over Glass Coffee Carafe",
        "category": "Home & Kitchen",
        "price": 999,
        "stock": 30,
        "attributes": {"capacity_ml": 600, "material": "Borosilicate Glass"},
    },
]

products.insert_many(catalog_items)

# Restock ELEC-102 and apply a 10% price update on Electronics
products.update_one({"sku": "ELEC-102"}, {"$inc": {"stock": 5}})
products.update_many(
    {"category": "Electronics"},
    [{"$set": {"price": {"$round": [{"$multiply": ["$price", 0.9]}, 0]}}}],
)

category_summary = list(products.aggregate([
    {
        "$group": {
            "_id": "$category",
            "product_count": {"$sum": 1},
            "total_stock": {"$sum": "$stock"},
            "avg_price": {"$avg": "$price"},
        }
    },
    {"$sort": {"total_stock": -1}},
]))

for item in category_summary:
    item["avg_price"] = round(item["avg_price"], 2)

all_products = list(products.find({}, {"_id": 0}).sort("sku", 1))

print("=== Dynamic E-Commerce Product Catalog (ecommerce_db.products) ===")
print("\nUpdated Product Catalog:")
print(json.dumps(all_products, indent=2))

print("\nCategory Summary:")
print(json.dumps(category_summary, indent=2))

with open("ecommerce_catalog_report.txt", "w") as f:
    f.write("Dynamic E-Commerce Product Catalog Report (ecommerce_db.products)\n")
    f.write(f"Total products: {len(all_products)}\n\n")
    f.write("Catalog Items:\n" + json.dumps(all_products, indent=2) + "\n\n")
    f.write("Category Summary:\n" + json.dumps(category_summary, indent=2) + "\n")

client.close()
print("\nSaved report to ecommerce_catalog_report.txt")
print("Chapter 8 (Dynamic E-Commerce Product Catalog) completed successfully!")
