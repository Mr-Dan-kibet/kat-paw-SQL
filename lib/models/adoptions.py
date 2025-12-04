from sqlalchemy import Column, Integer,String, Date, ForeignKey
from sqlalchemy.orm import relationship
from lib.models.base import Base



# creates class for table adoptions

class Adoption(Base):

    __tablename__ = 'adoptions'
    id = Column(Integer, primary_key=True)
    cat_id = Column(Integer, ForeignKey('cats.id'))
    owner_id = Column(Integer, ForeignKey('owners.id'))
    date_adopted = Column(Date, nullable=False)
    status = Column(String, nullable=False)

    # Relationship between cats abd adoptions tables
    cat = relationship('Cat', back_populates='adoptions')
    # Relationship between owners abd adoptions tables
    owner = relationship('Owner', back_populates='adoptions')

    # string representation of an adoption record
    def __repr__(self):
        return f"<Adoption(id={self.id}, cat_id={self.cat_id}, owner_id={self.owner_id}, status='{self.status}')>"

    # class method to create a new adoption record
    @classmethod
    def create(cls, session, cat_id, owner_id, date_adopted, status):
        """Create a new adoption record."""
        try:
            adoption = cls(
                cat_id=cat_id,
                owner_id=owner_id,
                date_adopted=date_adopted,
                status=status
            )
            # Add and commit the new adoption record to the session
            session.add(adoption)
            session.commit()
            return adoption
        # Handle exceptions during creation
        except Exception as e:
            session.rollback()
            print(f"Error creating adoption: {e}")
            return None

    # class method to get all adoption records using query method
    @classmethod
    def get_all(cls, session):
        """Get all adoption records."""
        return session.query(cls).all()

    # class method to get(read) adoption record by ID
    @classmethod
    def get_by_id(cls, session, id):
        """Get adoption by ID."""
        return session.get(cls, id)

    # class method to update adoption record
    @classmethod
    def update(cls, session, id, cat_id=None, owner_id=None, date_adopted=None, status=None):
        """Update adoption details."""
        try:
            adoption = session.get(cls, id)
            if not adoption:
                return None
            if cat_id:
                adoption.cat_id = cat_id
            if owner_id:
                adoption.owner_id = owner_id
            if date_adopted:
                adoption.date_adopted = date_adopted
            if status:
                adoption.status = status
            session.commit()
            return adoption
        except Exception as e:
            session.rollback()
            print(f"Error updating adoption: {e}")
            return None

    # class method to delete adoption record
    @classmethod
    def delete(cls, session, id):
        """Delete an adoption record."""
        try:
            record = session.get(cls, id)
            if not record:
                return False
            session.delete(record)
            session.commit()
            return True
        except Exception as e:
            session.rollback()
            print(f"Error deleting adoption: {e}")
            return False

    # additional class methods for specific read/get queries
    @classmethod
    def list_by_owner(cls, session, owner_id):
        """Get all adoptions by a specific owner."""
        return session.query(cls).filter(cls.owner_id == owner_id).all()

    @classmethod
    def list_by_cat(cls, session, cat_id):
        """Get all adoptions for a specific cat."""
        return session.query(cls).filter(cls.cat_id == cat_id).all()

    @classmethod
    def find_by_status(cls, session, status):
        """Find adoptions by status (case-insensitive partial match)."""
        return session.query(cls).filter(cls.status.ilike(f"%{status}%")).all()