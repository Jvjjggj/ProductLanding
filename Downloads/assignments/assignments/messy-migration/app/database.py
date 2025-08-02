import sqlite3

def init_db():
    conn = sqlite3.connect('shortener.db')
    cursor = conn.cursor()

    cursor.execute('''
        CREATE TABLE IF NOT EXISTS urls (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            original_url TEXT NOT NULL,
            short_code TEXT UNIQUE NOT NULL,
            visit_count INTEGER DEFAULT 0
        )
    ''')

    conn.commit()
    conn.close()
