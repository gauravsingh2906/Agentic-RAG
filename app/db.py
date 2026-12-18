import os

import psycopg
from psycopg.rows import dict_row

DATABASE_URL = os.getenv("DATABASE_URL", "postgresl://rag:rag@localhost:5432/rag")

def connect():
    return psycopg.connect(DATABASE_URL,autocommit=True,row_factory=dict_row)