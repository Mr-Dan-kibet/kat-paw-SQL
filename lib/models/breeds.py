from sqlalchemy import Column, Integer, String
from sqlalchemy.orm import relationship
from .base import Base

# creates class for table breeds

class Breed(Base):

    __tablename__ = 'breeds'

    id = Column(Integer, primary_key = True)
    name = Column(String, nullable = False)

    # Relationship between cats and breeds
    cats = relationship('Cat', back_populates='breed')
