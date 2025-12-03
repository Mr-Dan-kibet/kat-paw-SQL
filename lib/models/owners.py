from sqlalchemy import Column, Integer, String, Date
from sqlalchemy.orm import relationship
from .base import Base

# Creates class for table owners

class Owner(Base):

    __tablename__ = 'owners'

    id = Column(Integer, primary_key=True)
    owner_name = Column(String, nullable=False)
    date_of_birth = Column (Date, nullable= True)
    family_type = Column(String, nullable=False)
    family_size = Column(Integer, nullable=False)
    residence = Column(String, nullable=False)

    # Relationship between owners and adoptions
    adoptions = relationship('Adoption', back_populates='owner')
