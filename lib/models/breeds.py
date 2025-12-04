from sqlalchemy import Column, Integer, String
from sqlalchemy.orm import relationship
from lib.models.base import Base

class Breed(Base):

    __tablename__ = "breeds"

    id = Column(Integer, primary_key=True)
    name = Column(String, nullable=False)

    # Relationship between breeds and cats tables
    cats = relationship("Cat", back_populates="breed")
    # String representation of a breed
    def __repr__(self):
        return f"<Breed(id={self.id}, name='{self.name}')>"

    # class method to create a new breed
    @classmethod
    def create(cls, session, name):
        """Create a new breed."""
        try:
            breed = cls(name=name)
            session.add(breed)
            session.commit()
            return breed
        except Exception as e:
            session.rollback()
            print(f"Error creating breed: {e}")
            return None

    # class method to get all breeds
    @classmethod
    def get_all(cls, session):
        """Get all breeds."""
        return session.query(cls).all()

    # class method to get breed by ID
    @classmethod
    def get_by_id(cls, session, id):
        """Get breed by ID."""
        return session.get(cls, id)

    # class method to update breed name
    @classmethod
    def update(cls, session, id, new_name):
        """Update breed name."""
        try:
            breed = session.get(cls, id)
            if not breed:
                return None
            breed.name = new_name
            session.commit()
            return breed
        except Exception as e:
            session.rollback()
            print(f"Error updating breed: {e}")
            return None

    # class method to delete a breed
    @classmethod
    def delete(cls, session, id):
        """Delete a breed."""
        try:
            breed = session.get(cls, id)
            if not breed:
                return False
            session.delete(breed)
            session.commit()
            return True
        # Handle exceptions during deletion
        except Exception as e:
            session.rollback()
            print(f"Error deleting breed: {e}")
            return False

    # class method to find breeds by name
    @classmethod
    def find_by_name(cls, session, name):
        """Find breeds by name (case-insensitive partial match)."""
        return session.query(cls).filter(cls.name.ilike(f"%{name}%")).all()