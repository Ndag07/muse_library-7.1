from flask import Blueprint, render_template, redirect, url_for, flash
from flask_login import login_required, current_user
from models import db, Book, Borrow
from datetime import datetime

main_bp = Blueprint('main', __name__)

@main_bp.route('/')
def home():
    books = Book.query.all()
    return render_template('home.html', books=books)

@main_bp.route('/borrow/<int:book_id>', methods=['POST'])
@login_required
def borrow_book(book_id):
    book = Book.query.get_or_404(book_id)
    if book.stock <= 0:
        flash('Stok buku habis.', 'danger')
        return redirect(url_for('main.home'))
    existing = Borrow.query.filter_by(user_id=current_user.id, book_id=book_id, status='pending').first()
    if existing:
        flash('Anda sudah mengajukan peminjaman buku ini.', 'warning')
        return redirect(url_for('main.home'))
    borrow = Borrow(user_id=current_user.id, book_id=book_id)
    db.session.add(borrow)
    db.session.commit()
    flash('Permintaan peminjaman berhasil diajukan!', 'success')
    return redirect(url_for('main.dashboard'))

@main_bp.route('/dashboard')
@login_required
def dashboard():
    if current_user.role == 'admin':
        borrows = Borrow.query.order_by(Borrow.requested_at.desc()).all()
    else:
        borrows = Borrow.query.filter_by(user_id=current_user.id).order_by(Borrow.requested_at.desc()).all()
    return render_template('dashboard.html', borrows=borrows)
