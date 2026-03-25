from fastapi import FastAPI, Depends
from sqlalchemy.orm import Session
from database import Base, engine, SessionLocal
from models.customer import Customer
from services.ingestion import ingest_data
from fastapi.encoders import jsonable_encoder
from fastapi import HTTPException

app = FastAPI()

# Create tables
Base.metadata.create_all(bind=engine)


#  Dependency for DB session (best practice)
def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()


#  Ingestion API
@app.post("/api/ingest")
def ingest():
    count = ingest_data()
    return {
        "status": "success",
        "records_processed": count
    }


# Customers API (with pagination + total count)
@app.get("/api/customers")
def get_customers(page: int = 1, limit: int = 10, db: Session = Depends(get_db)):

    offset = (page - 1) * limit

    # Total count (important for frontend/interview)
    total = db.query(Customer).count()

    customers = db.query(Customer)\
        .offset(offset)\
        .limit(limit)\
        .all()

    result = []
    for c in customers:
        result.append({
            "customer_id": c.customer_id,
            "first_name": c.first_name,
            "last_name": c.last_name,
            "email": c.email,
            "phone": c.phone,
            "address": c.address,
            "date_of_birth": str(c.date_of_birth) if c.date_of_birth else None,
            "account_balance": float(c.account_balance) if c.account_balance else 0,
            "created_at": str(c.created_at) if c.created_at else None
        })

    return jsonable_encoder({
        "data": result,
        "page": page,
        "limit": limit,
        "total_records": total,
        "total_pages": (total + limit - 1) // limit
    })

@app.get("/api/customers/{customer_id}")
def get_customer_by_id(customer_id: str, db: Session = Depends(get_db)):

    customer = db.query(Customer).filter_by(customer_id=customer_id).first()

    if not customer:
        raise HTTPException(status_code=404, detail="Customer not found")

    result = {
        "customer_id": customer.customer_id,
        "first_name": customer.first_name,
        "last_name": customer.last_name,
        "email": customer.email,
        "phone": customer.phone,
        "address": customer.address,
        "date_of_birth": str(customer.date_of_birth) if customer.date_of_birth else None,
        "account_balance": float(customer.account_balance) if customer.account_balance else 0,
        "created_at": str(customer.created_at) if customer.created_at else None
    }

    return jsonable_encoder({
        "data": result
    })