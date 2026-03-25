import requests
from database import SessionLocal
from models.customer import Customer

FLASK_URL = "http://mock-server:5000/api/customers"

def ingest_data():
    db = SessionLocal()
    page = 1
    total = 0

    while True:
        res = requests.get(f"{FLASK_URL}?page={page}&limit=10")
        data = res.json()["data"]

        if not data:
            break

        for c in data:
            existing = db.query(Customer).filter_by(customer_id=c["customer_id"]).first()

            if existing:
                for key, value in c.items():
                    setattr(existing, key, value)
            else:
                db.add(Customer(**c))

            total += 1

        db.commit()
        page += 1

    return total