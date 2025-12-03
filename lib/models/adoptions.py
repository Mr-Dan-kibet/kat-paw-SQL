from sqlalchemy import Column, Integer,String, Date, ForeignKey
from sqlalchemy.orm import relationship
from .base import Base


# creates class for table adoptions

class Adoption(Base):

    __tablename__ = 'adoptions'
    id = Column(Integer, primary_key=True)
    cat_id =Column(Integer, ForeignKey('cats.id'))
    owner_id = Column(Integer, ForeignKey('owners.id'))
    date_adopted = Column(Date, nullable=False)
    status = Column(String, nullable=False)

    # Relationship between cats and adoptions
    cat = relationship('Cat', back_populates='adoptions')
    # Relationship between owners and adoptions
    owner = relationship('Owner', back_populates='adoptions')

    