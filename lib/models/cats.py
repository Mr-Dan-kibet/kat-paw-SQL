from sqlalchemy import Column, Integer, String, Date, ForeignKey
from sqlalchemy.orm import relationship
from .base import Base

# creates class for table cats

class Cat(Base):

    __tablename__ = 'cats'

    id = Column(Integer, primary_key=True)
    cat_name = Column(String, nullable=False)
    gender = Column(String, nullable=False)
    date_of_birth = Column (Date, nullable= True)
    breed_id = Column (Integer, ForeignKey('breeds.id'))

    # Relationship between cats and breeds
    breed = relationship('Breed', back_populates='cats')
    # Relationship between owners and adoptions
    adoptions = relationship('Adoption', back_populates='cat')

