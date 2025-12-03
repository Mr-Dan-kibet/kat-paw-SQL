from sqlalchemy import Column, String, Integer, Date, ForeignKey
from sqlalchemy.orm import relationship, declarative_base

Base = declarative_base()

# creates class for table breeds

class Breed(Base):

    __tablename__ = 'breeds'

    id = Column(Integer, primary_key = True)
    name = Column(String, nullable = False)

    # Relationship between cats and breeds
    cats = relationship('Cat', back_populates='breed')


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

    