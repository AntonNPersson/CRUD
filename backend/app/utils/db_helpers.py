from database import db
from sqlalchemy.exc import IntegrityError, SQLAlchemyError

def safe_commit():
    """Safely commit with automatic rollback"""
    try:
        db.session.commit()
    except IntegrityError as e:
        db.session.rollback()
        raise ValueError("Duplicate entry or constraint violation")
    except SQLAlchemyError as e:
        db.session.rollback()
        raise Exception(f"Database error: {str(e)}")
    
def safe_delete(obj):
    """Safely delete an object"""
    try:
        db.session.delete(obj)
        db.session.commit()
    except SQLAlchemyError as e:
        db.session.rollback()
        raise Exception(f"Database error: {str(e)}")