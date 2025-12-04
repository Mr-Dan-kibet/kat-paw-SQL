from sqlalchemy import Column, Integer, String, Date
from sqlalchemy.orm import relationship
from lib.models.base import Base


# Creates class for table owners

class Owner(Base):

    __tablename__ = "owners"

    id = Column(Integer, primary_key=True)
    owner_name = Column(String, nullable=False)
    date_of_birth = Column(Date, nullable=True)
    family_type = Column(String, nullable=False)
    family_size = Column(Integer, nullable=False)
    residence = Column(String, nullable=False)

    # Relationship between owners and adoptions tables
    adoptions = relationship('Adoption', back_populates='owner')

    def __repr__(self):
        return f"<Owner(id={self.id}, name='{self.owner_name}')>"

    
    @classmethod
    def create(cls, session, owner_name, date_of_birth, family_type, family_size, residence):
        """Create a new owner."""
        try:
            owner = cls(
                owner_name=owner_name,
                date_of_birth=date_of_birth,
                family_type=family_type,
                family_size=family_size,
                residence=residence
            )
            session.add(owner)
            session.commit()
            return owner
        except Exception as e:
            session.rollback()
            print(f"Error creating owner: {e}")
            return None

    @classmethod
    def get_all(cls, session):
        """Get all owners."""
        return session.query(cls).all()

    @classmethod
    def get_by_id(cls, session, id):
        """Get owner by ID."""
        return session.get(cls, id)

    @classmethod
    def update(cls, session, id, name=None, dob=None, family_type=None, family_size=None, residence=None):
        """Update owner details."""
        try:
            owner = session.get(cls, id)
            if not owner:
                return None
            if name:
                owner.owner_name = name
            if dob:
                owner.date_of_birth = dob
            if family_type:
                owner.family_type = family_type
            if family_size:
                owner.family_size = family_size
            if residence:
                owner.residence = residence
            session.commit()
            return owner
        except Exception as e:
            session.rollback()
            print(f"Error updating owner: {e}")
            return None

    @classmethod
    def delete(cls, session, id):
        """Delete an owner."""
        try:
            owner = session.get(cls, id)
            if not owner:
                return False
            session.delete(owner)
            session.commit()
            return True
        except Exception as e:
            session.rollback()
            print(f"Error deleting owner: {e}")
            return False

    @classmethod
    def find_by_name(cls, session, name):
        """Find owners by name (case-insensitive partial match)."""
        return session.query(cls).filter(cls.owner_name.ilike(f"%{name}%")).all()

    @classmethod
    def find_by_residence(cls, session, residence):
        """Find owners by residence (case-insensitive partial match)."""
        return session.query(cls).filter(cls.residence.ilike(f"%{residence}%")).all()