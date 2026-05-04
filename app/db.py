import os
import psycopg2
import time
import logging
from psycopg2.extras import RealDictCursor
from contextlib import contextmanager

logger = logging.getLogger(__name__)

class Database:
    def __init__(self, database_url: str | None = None):
        self.database_url = database_url or os.getenv("DATABASE_URL")

        if not self.database_url:
            raise ValueError("DATABASE_URL is missing")
        
        self._wait_for_db()

    def _wait_for_db(self):
        max_retries = 10
        retry_interval = 2
        for i in range(max_retries):
            try:
                conn = psycopg2.connect(self.database_url)
                conn.close()
                logger.info("Successfully connected to the database.")
                return
            except psycopg2.OperationalError as e:
                logger.warning(f"Database not ready (attempt {i+1}/{max_retries}): {e}")
                time.sleep(retry_interval)
        
        raise Exception("Could not connect to the database after multiple retries.")

    @contextmanager
    def connection(self):
        conn = psycopg2.connect(self.database_url)
        try:
            yield conn
            conn.commit()
        except Exception:
            conn.rollback()
            raise
        finally:
            conn.close()

    @contextmanager
    def cursor(self):
        with self.connection() as conn:
            with conn.cursor(cursor_factory=RealDictCursor) as cur:
                yield cur