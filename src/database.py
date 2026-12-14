import sqlite3

class Database:
    def __init__(self):
        self.conn = sqlite3.connect(':memory:')
        self.cursor = self.conn.cursor()
        self.cursor.execute('''
            CREATE TABLE IF NOT EXISTS results (
                x REAL PRIMARY KEY,
                result INTEGER
            )
        ''')
        self.conn.commit()

    def add_data(self, x: float, result: int):
        self.cursor.execute('INSERT OR REPLACE INTO results (x, result) VALUES (?, ?)', (x, result))
        self.conn.commit()

    def get_data(self, x: float):
        self.cursor.execute('SELECT result FROM results WHERE x = ?', (x,))
        row = self.cursor.fetchone()
        return row[0] if row else None

    def delete_data(self, x: float):
        self.cursor.execute('DELETE FROM results WHERE x = ?', (x,))
        self.conn.commit()