from sqlalchemy import Column, Integer, String, Float
from db import Base

class Order(Base):
    __tablename__ = "orders"
    id = Column(Integer, primary_key=True, index=True)
    symbol = Column(String, index=True)
    side = Column(String)
    price = Column(Float)
    volume = Column(Float)
