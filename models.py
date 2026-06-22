from database import connect_db

class LibraryManager:
    # --- KİTAP CRUD ---
    @staticmethod
    def add_book(title, author, isbn):
        try:
            conn = connect_db()
            cursor = conn.cursor()
            cursor.execute("INSERT INTO books (title, author, isbn) VALUES (?, ?, ?)", (title, author, isbn))
            conn.commit()
            return True
        except Exception as e:
            print(f"Hata: {e}")
            return False
        finally:
            conn.close()

    @staticmethod
    def get_books():
        conn = connect_db()
        cursor = conn.cursor()
        cursor.execute("SELECT * FROM books")
        books = cursor.fetchall()
        conn.close()
        return books

    # --- ÜYE CRUD ---
    @staticmethod
    def add_member(name, email):
        try:
            conn = connect_db()
            cursor = conn.cursor()
            cursor.execute("INSERT INTO members (name, email) VALUES (?, ?)", (name, email))
            conn.commit()
            return True
        except Exception as e:
            print(f"Hata: {e}")
            return False
        finally:
            conn.close()

    # --- ÖDÜNÇ ALMA / İADE İŞLEMLERİ ---
    @staticmethod
    def borrow_book(book_id, member_id):
        conn = connect_db()
        cursor = conn.cursor()
        
        # Kitap müsait mi kontrol et
        cursor.execute("SELECT is_available FROM books WHERE id = ?", (book_id,))
        result = cursor.fetchone()
        
        if result and result[0] == 1:
            # Ödünç kaydı aç ve kitabın durumunu güncelle
            cursor.execute("INSERT INTO borrowings (book_id, member_id) VALUES (?, ?)", (book_id, member_id))
            cursor.execute("UPDATE books SET is_available = 0 WHERE id = ?", (book_id,))
            conn.commit()
            conn.close()
            return True
        conn.close()
        return False

    @staticmethod
    def return_book(book_id):
        conn = connect_db()
        cursor = conn.cursor()
        
        # Kitap ödünç verilmiş mi kontrol et
        cursor.execute("SELECT id FROM borrowings WHERE book_id = ? AND return_date IS NULL", (book_id,))
        borrow_id = cursor.fetchone()
        
        if borrow_id:
            # İade tarihini güncelle ve kitabı boşa çıkar
            cursor.execute("UPDATE borrowings SET return_date = date('now') WHERE id = ?", (borrow_id[0],))
            cursor.execute("UPDATE books SET is_available = 1 WHERE id = ?", (book_id,))
            conn.commit()
            conn.close()
            return True
        conn.close()
        return False