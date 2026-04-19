# 📚 Muse Library

Aplikasi perpustakaan modern dengan Flask & SQLite.

## 🚀 Cara Menjalankan

### 1. Install Dependencies

```bash
cd muse_library
pip install -r requirements.txt
```

### 2. Jalankan Server

```bash
python app.py
```

Server akan berjalan di `http://127.0.0.1:5000`

Database dan seed data otomatis dibuat saat pertama kali dijalankan.

### 3. Akun Default

| Role  | Email            | Password  |
|-------|------------------|-----------|
| Admin | admin@muse.com   | admin123  |
| User  | user1@muse.com   | user123   |

## 📁 Struktur Folder

```
muse_library/
├── app.py              # Entry point
├── models.py           # Database models
├── forms.py            # Form definitions
├── requirements.txt    # Dependencies
├── routes/
│   ├── auth.py         # Login, Register, Logout
│   ├── main.py         # Home, Dashboard, Borrow
│   └── admin.py        # Book & Borrow management
├── templates/
│   ├── base.html       # Base layout
│   ├── home.html       # Homepage
│   ├── login.html      # Login page
│   ├── register.html   # Register page
│   ├── dashboard.html  # User/Admin dashboard
│   ├── admin_books.html# Book management
│   └── book_form.html  # Add/Edit book form
└── instance/
    └── database.db     # SQLite (auto-generated)
```

## ✨ Fitur

- 🔐 Register & Login dengan password hashing
- 👤 Role-based access (User & Admin)
- 📖 Katalog buku dengan card layout
- 📋 Sistem peminjaman (Pending/Disetujui/Ditolak)
- 📊 Dashboard untuk user dan admin
- 🎨 UI modern dengan warna beige/coklat
- 📱 Responsive design
