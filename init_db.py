import sqlite3

conn = sqlite3.connect('todo.db')
cursor = conn.cursor()

cursor.execute('''
CREATE TABLE category (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    name TEXT NOT NULL
)
''')

cursor.execute('''
CREATE TABLE todo (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    title TEXT NOT NULL,
    category_id INTEGER,
    FOREIGN KEY (category_id) REFERENCES category(id)
)
''')

cursor.executemany('INSERT INTO category (name) VALUES (?)', [('Pribadi',), ('Riset',)])
conn.commit()
conn.close()

print("Database berhasil dibuat!")
