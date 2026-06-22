from database import create_tables
from models import LibraryManager

def menu():
    create_tables() # Başlangıçta tabloların olduğundan emin ol
    while True:
        print("\n--- KÜTÜPHANE YÖNETİM SİSTEMİ ---")
        print("1. Kitap Ekle")
        print("2. Kitapları Listele")
        print("3. Üye Ekle")
        print("4. Kitap Ödünç Ver")
        print("5. Kitap İade Al")
        print("6. Çıkış")
        
        choice = input("Seçiminiz (1-6): ")
        
        if choice == '1':
            title = input("Kitap Adı: ")
            author = input("Yazar: ")
            isbn = input("ISBN: ")
            if LibraryManager.add_book(title, author, isbn):
                print("Kitap başarıyla eklendi!")
        
        elif choice == '2':
            books = LibraryManager.get_books()
            print("\nID | Kitap Adı | Yazar | ISBN | Durum (1:Müsait, 0:Ödünçte)")
            print("-" * 60)
            for b in books:
                print(f"{b[0]} | {b[1]} | {b[2]} | {b[3]} | {b[4]}")
        
        elif choice == '3':
            name = input("Üye Adı Soyadı: ")
            email = input("E-posta: ")
            if LibraryManager.add_member(name, email):
                print("Üye başarıyla kaydedildi!")
                
        elif choice == '4':
            book_id = int(input("Ödünç verilecek Kitap ID: "))
            member_id = int(input("Üye ID: "))
            if LibraryManager.borrow_book(book_id, member_id):
                print("Kitap başarıyla ödünç verildi.")
            else:
                print("Hata: Kitap bulunamadı veya zaten ödünçte!")
                
        elif choice == '5':
            book_id = int(input("İade edilecek Kitap ID: "))
            if LibraryManager.return_book(book_id):
                print("Kitap başarıyla iade alındı.")
            else:
                print("Hata: Bu kitap zaten kütüphanede veya geçersiz ID.")
                
        elif choice == '6':
            print("Sistemden çıkılıyor...")
            break
        else:
            print("Geçersiz seçim, tekrar deneyin.")

if __name__ == "__main__":
    menu()