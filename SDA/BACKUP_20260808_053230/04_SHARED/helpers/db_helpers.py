\"\"\"
DB HELPERS - Database Helpers
\"\"\"

from typing import List, Dict, Any, Optional
from sqlalchemy import create_engine, text
from sqlalchemy.orm import sessionmaker, Session
from contextlib import contextmanager

class DBHelpers:
    _engine = None
    _Session = None
    
    @classmethod
    def init_db(cls, connection_string: str, pool_size: int = 10):
        cls._engine = create_engine(connection_string, pool_size=pool_size, pool_pre_ping=True, pool_recycle=3600)
        cls._Session = sessionmaker(bind=cls._engine)
    
    @classmethod
    def get_session(cls) -> Session:
        if cls._Session is None:
            raise Exception("Database not initialized. Call init_db() first.")
        return cls._Session()
    
    @classmethod
    @contextmanager
    def get_session_context(cls):
        session = cls.get_session()
        try:
            yield session
            session.commit()
        except Exception:
            session.rollback()
            raise
        finally:
            session.close()
    
    @classmethod
    def execute_query(cls, query: str, params: Optional[Dict] = None) -> List[Dict]:
        with cls.get_session_context() as session:
            result = session.execute(text(query), params or {})
            return [dict(row) for row in result]
    
    @classmethod
    def execute_query_one(cls, query: str, params: Optional[Dict] = None) -> Optional[Dict]:
        results = cls.execute_query(query, params)
        return results[0] if results else None
    
    @classmethod
    def execute_update(cls, query: str, params: Optional[Dict] = None) -> int:
        with cls.get_session_context() as session:
            result = session.execute(text(query), params or {})
            return result.rowcount
