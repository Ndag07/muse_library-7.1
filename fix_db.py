from app import create_app, db

app = create_app()
with app.app_context():
    print("Menghapus database lama jika ada...")
    db.drop_all() 
    print("Membuat database baru...")
    db.create_all()
    print("Database BERHASIL dibuat dengan tabel User, Book, dan Borrow!")