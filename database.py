import sqlite3
from contextlib import contextmanager
from queries import *

class DB():
    def __init__(self, name = 'test.db'):
        self.name = name

    @contextmanager
    def _get_connection(self):
        conn = sqlite3.connect(self.name)
        try:
            yield conn
        finally:
            conn.close()

    def execute(self, query ):
        query = query.replace('--','')
        with self._get_connection() as conn:
            cursor = conn.cursor()
            cursor.execute(query)
            data = cursor.fetchall()
            conn.commit()
            return data

    def execute_data(self, query, data = None ):
        query = query.replace('--','')
        if type(data) == str:
            data = [data]
        with self._get_connection() as conn:
            cursor = conn.cursor()
            cursor.execute(query, data)
            data = cursor.fetchall()
            conn.commit()
            return data

def create_db():
    db = DB()
    db.execute(DROP + 'poker')
    db.execute(DROP + 'victor')
    db.execute(DROP + 'casino')
    db.execute(PRAGMA)
    db.execute(CREATE_POKER)
    db.execute(CREATE_VICTOR)
    db.execute(CREATE_CASINO)
    for ada_vong in POKERS:
        db.execute_data(INSERT_POKERS, ada_vong)
    for ada_vong in VICTORS:
        db.execute_data(INSERT_VICTORS, ada_vong)
    for ada_vong in CASINOS:
        db.execute_data(INSERT_CASINOS, ada_vong)
    return db

if __name__ == '__main__':
    db = create_db()
    result = db.execute(SELECT + 'poker')
    print(result)
