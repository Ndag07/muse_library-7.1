import os
from functools import wraps
from flask import Blueprint, render_template, redirect, url_for, flash, abort, current_app
from flask_login import login_required, current_user
from werkzeug.utils import secure_filename
from models import db, Book, Borrow
from forms import BookForm
from datetime import datetime

admin_bp = Blueprint('admin', __name__, url_prefix='/admin')

def admin_required(f):
    @wraps(f)
    @login_required
    def decorated(*args, **kwargs):
        if current_user.role != 'admin':
            abort(403)
        return f(*args, **kwargs)
    return decorated

# --- MANAJEMEN BUKU ---

@admin_bp.route('/books')
@admin_required
def manage_books():
    books = Book.query.all()
    return render_template('admin_books.html', books=books)

@admin_bp.route('/books/add', methods=['GET', 'POST'])
@admin_required
def add_book():
    form = BookForm()
    if form.validate_on_submit():
        filename = None
        if form.cover.data:
            file = form.cover.data
            filename = secure_filename(file.filename)
            # Simpan file ke folder static/uploads
            file.save(os.path.join(current_app.root_path, 'static', 'uploads', filename))

        book = Book(
            title=form.title.data, 
            author=form.author.data, 
            stock=form.stock.data,
            cover=filename
        )
        db.session.add(book)
        db.session.commit()
        flash('Buku berhasil ditambahkan!', 'success')
        return redirect(url_for('admin.manage_books'))
    return render_template('book_form.html', form=form, title='Tambah Buku')

@admin_bp.route('/books/edit/<int:book_id>', methods=['GET', 'POST'])
@admin_required
def edit_book(book_id):
    book = Book.query.get_or_404(book_id)
    form = BookForm(obj=book)
    if form.validate_on_submit():
        if form.cover.data:
            file = form.cover.data
            filename = secure_filename(file.filename)
            file.save(os.path.join(current_app.root_path, 'static', 'uploads', filename))
            book.cover = filename 

        book.title = form.title.data
        book.author = form.author.data
        book.stock = form.stock.data
        db.session.commit()
        flash('Buku berhasil diperbarui!', 'success')
        return redirect(url_for('admin.manage_books'))
    return render_template('book_form.html', form=form, title='Edit Buku')

@admin_bp.route('/books/delete/<int:book_id>', methods=['POST'])
@admin_required
def delete_book(book_id):
    book = Book.query.get_or_404(book_id)
    db.session.delete(book)
    db.session.commit()
    flash('Buku berhasil dihapus!', 'success')
    return redirect(url_for('admin.manage_books'))

# --- MANAJEMEN PEMINJAMAN ---

@admin_bp.route('/borrow/<int:borrow_id>/approve', methods=['POST'])
@admin_required
def approve_borrow(borrow_id):
    borrow = Borrow.query.get_or_404(borrow_id)
    
    if borrow.status != 'pending':
        flash('Peminjaman sudah diproses.', 'warning')
        return redirect(url_for('main.dashboard'))
    
    if borrow.book.stock <= 0:
        flash('Stok buku habis, tidak dapat disetujui.', 'danger')
        return redirect(url_for('main.dashboard'))
    
    borrow.status = 'approved'
    borrow.responded_at = datetime.utcnow()
    borrow.book.stock -= 1 # Stok berkurang
    db.session.commit()
    flash('Peminjaman disetujui!', 'success')
    return redirect(url_for('main.dashboard'))

@admin_bp.route('/borrow/<int:borrow_id>/reject', methods=['POST'])
@admin_required
def reject_borrow(borrow_id):
    borrow = Borrow.query.get_or_404(borrow_id)
    
    if borrow.status != 'pending':
        flash('Peminjaman sudah diproses.', 'warning')
        return redirect(url_for('main.dashboard'))
    
    borrow.status = 'rejected'
    borrow.responded_at = datetime.utcnow()
    db.session.commit()
    flash('Peminjaman ditolak.', 'info')
    return redirect(url_for('main.dashboard'))

# Route ini menggunakan @login_required agar USER bisa mengaksesnya
@admin_bp.route('/borrow/<int:borrow_id>/return', methods=['POST'])
@login_required
def return_book(borrow_id):
    borrow = Borrow.query.get_or_404(borrow_id)
    
    # Keamanan: Hanya pemilik peminjaman atau Admin yang bisa mengembalikan
    if borrow.user_id != current_user.id and current_user.role != 'admin':
        abort(403)
    
    if borrow.status != 'approved':
        flash('Buku belum dipinjam atau sudah dikembalikan.', 'warning')
        return redirect(url_for('main.dashboard'))
    
    borrow.status = 'returned'
    borrow.book.stock += 1 # Stok bertambah kembali
    db.session.commit()
    flash('Terima kasih! Buku berhasil dikembalikan.', 'success')
    return redirect(url_for('main.dashboard'))