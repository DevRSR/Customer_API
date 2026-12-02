from fastapi import FastAPI, Depends, HTTPException
from sqlalchemy.orm import Session
from typing import List
from model import Customer
from schemas import CustomerOut
from database import sessionLocal, Base, engine


app = FastAPI()



def get_db():
    db = sessionLocal()

    try:
        yield db

    finally:
        db.close()



@app.get("/")
def read_root():
    return "Welcome to Customer API"

@app.get("/customers", response_model=List[CustomerOut])
def get_customers(db: Session = Depends(get_db)):
    return db.query(Customer).all()

@app.get("/customers/{customer_id}", response_model = CustomerOut)
def get_specific_customer(customer_id: int, db: Session = Depends(get_db)):

    customer = db.query(Customer).filter(Customer.id == customer_id).first()

    if customer is None:
        raise HTTPException(status_code=404, detail=f"Customer with id: {customer_id} doesn't exist!")

    return customer
