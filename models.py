from sqlalchemy.ext.declarative import declarative_base
from sqlalchemy import Column, Integer, String, Float

Base = declarative_base()

class Item(Base):
    __tablename__= "Items"

    id = Column(Integer(), primary_key=True)
    name= Column(String(),nullable=False)
    description= Column(String())
    price = Column(Float(), nullable=False)

class Supplier(Base):
    __tablename__= "Suppliers"

    id = Column(Integer(), primary_key=True)
    name= Column(String(),nullable=False)
    location = Column(String())
    phone = Column(Integer(), nullable=False)

class Customer(Base):
    __tablename__= "Customers"

    id = Column(Integer(), primary_key=True)
    name= Column(String(),nullable=False)
    location = Column(String())
    phone = Column(Integer(), nullable=False)
    email = Column(String(), nullable=False)