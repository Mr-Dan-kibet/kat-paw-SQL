from sqlalchemy import Column, Integer, String, Date, ForeignKey
from sqlalchemy.orm import relationship
from lib.models.base import Base

class Cat(Base):

    __tablename__ = 'cats'

    id = Column(Integer, primary_key=True)
    cat_name = Column(String, nullable=False)
    gender = Column(String, nullable=False)
    date_of_birth = Column(Date, nullable=True)
    breed_id = Column(Integer, ForeignKey('breeds.id'))

    # Relationships between cats, breeds, and adoptions tables
    breed = relationship('Breed', back_populates='cats')
    adoptions = relationship('Adoption', back_populates='cat')

    def __repr__(self):
        return f"<Cat(id={self.id}, name='{self.cat_name}', gender='{self.gender}')>"

    @classmethod
    def create(cls, session, cat_name, gender, date_of_birth, breed_id):
        """Create a new cat."""
        try:
            cat = cls(
                cat_name=cat_name,
                gender=gender,
                date_of_birth=date_of_birth,
                breed_id=breed_id
            )
            session.add(cat)
            session.commit()
            return cat
        except Exception as e:
            session.rollback()
            print(f"Error creating cat: {e}")
            return None

    @classmethod
    def get_all(cls, session):
        """Get all cats."""
        return session.query(cls).all()

    @classmethod
    def get_by_id(cls, session, id):
        """Get cat by ID."""
        return session.get(cls, id)

    @classmethod
    def update(cls, session, id, name=None, gender=None, dob=None, breed_id=None):
        """Update cat details."""
        try:
            cat = session.get(cls, id)
            if not cat:
                return None
            if name:
                cat.cat_name = name
            if gender:
                cat.gender = gender
            if dob:
                cat.date_of_birth = dob
            if breed_id:
                cat.breed_id = breed_id
            session.commit()
            return cat
        except Exception as e:
            session.rollback()
            print(f"Error updating cat: {e}")
            return None

    @classmethod
    def delete(cls, session, id):
        """Delete a cat."""
        try:
            cat = session.get(cls, id)
            if not cat:
                return False
            session.delete(cat)
            session.commit()
            return True
        except Exception as e:
            session.rollback()
            print(f"Error deleting cat: {e}")
            return False

    @classmethod
    def find_by_name(cls, session, name):
        """Find cats by name (case-insensitive partial match)."""
        return session.query(cls).filter(cls.cat_name.ilike(f"%{name}%")).all()

    @classmethod
    def find_by_gender(cls, session, gender):
        """Find cats by gender."""
        return session.query(cls).filter(cls.gender == gender).all()

    @classmethod
    def find_by_breed(cls, session, breed_id):
        """Find cats by breed ID."""
        return session.query(cls).filter(cls.breed_id == breed_id).all()