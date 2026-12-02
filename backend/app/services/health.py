from sqlalchemy import text
from sqlalchemy.exc import SQLAlchemyError
from sqlalchemy.orm import Session


def database_is_up(db: Session) -> bool:
    """Run a trivial query. The traffic itself is what keeps a free Supabase project from pausing."""
    try:
        db.execute(text("SELECT 1"))
        return True
    except SQLAlchemyError:
        return False
