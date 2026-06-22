import unittest
import os
import sqlite3
from models import LibraryManager
import database

class TestLibrarySystem(unittest.TestCase):
    
    @classmethod
    def setUpClass(cls):
        # Test için geçici veritabanı ayarı yapıyoruz
        database.connect_db = lambda: sqlite3.connect("test_database.db")
        database.create_tables()

    def test_a_add_book(self):
        result = LibraryManager.add_book("Test Kitabı", "Test Yazarı", "123456789")
        self.assertTrue(result)

    def test_b_add_member(self):
        result = LibraryManager.add_member("Ahmet Yılmaz", "ahmet@email.com")
        self.assertTrue(result)

    def test_c_borrow_and_return(self):
        # Ödünç alma testi (Kitap ID: 1, Üye ID: 1)
        borrow_res = LibraryManager.borrow_book(1, 1)
        self.assertTrue(borrow_res)
        
        # İade etme testi
        return_res = LibraryManager.return_book(1)
        self.assertTrue(return_res)

    @classmethod
    def tearDownClass(cls):
        # Test bitince test veritabanını sil
        if os.path.exists("test_database.db"):
            os.remove("test_database.db")

if __name__ == "__main__":
    unittest.main()