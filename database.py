import sqlite3

def connect_db():
    conn = sqlite3.connect("database.db")
    # Yabancı anahtar kısıtlamalarını aktif et
    conn.execute("PRAGMA foreign_keys = ON;")
    return conn

def create_tables():
    conn = connect_db()
    cursor = conn.cursor()
    
    # Kitaplar Tablosu
    cursor.execute('''
        CREATE TABLE IF NOT EXISTS books (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            title TEXT NOT NULL,
            author TEXT NOT NULL,
            isbn TEXT UNIQUE NOT NULL,
            is_available INTEGER DEFAULT 1
        )
    ''')
    
    # Üyeler Tablosu
    cursor.execute('''
        CREATE TABLE IF NOT EXISTS members (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            name TEXT NOT NULL,
            email TEXT UNIQUE NOT NULL
        )
    ''')
    
    # Ödünç Alma Tablosu
    cursor.execute('''
        CREATE TABLE IF NOT EXISTS borrowings (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            book_id INTEGER,
            member_id INTEGER,
            borrow_date TEXT DEFAULT (date('now')),
            return_date TEXT,
            FOREIGN KEY (book_id) REFERENCES books(id),
            FOREIGN KEY (member_id) REFERENCES members(id)
        )
    ''')
    
    conn.commit()
    conn.close()

if __name__ == "__main__":
    create_tables()
    print("Veritabanı ve tablolar başarıyla oluşturuldu.")