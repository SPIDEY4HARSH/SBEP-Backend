from sqlalchemy import Column, Integer, String
from sqlalchemy.orm import relationship
from ..dbConnect import Base

class Customer(Base):
    __tablename__ = "customers"

    id = Column(Integer , primary_key = True, index=True)
    name = Column(String(100), index=True)
    email= Column(String(50), unique=True, index=True)
    phone = Column(String(50), unique=True, index=True)
    address = Column(String(50), index=True)
    gst_number = Column(String(50), unique=True, index=True)
    passwordHash = Column(String(100), index=True)