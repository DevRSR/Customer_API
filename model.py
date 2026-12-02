from sqlalchemy import Column, Integer, String
from database import Base, engine



class Customer(Base):
    __tablename__ = "customers"

    id = Column(Integer, primary_key=True, index=True)
    name = Column(String(100), nullable=False)
    email = Column(String(100), nullable=False)
    phone = Column(String(100), nullable=True)
    city = Column(String(100), nullable=True)


if __name__ == "__main__":
    Base.metadata.create_all(bind=engine)
    print("Table Created.")

