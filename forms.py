from flask_wtf import FlaskForm
from wtforms import StringField, PasswordField, IntegerField, SubmitField
from flask_wtf.file import FileField, FileAllowed  # <--- Tambahkan ini
from wtforms.validators import DataRequired, Email, EqualTo, Length, NumberRange

class LoginForm(FlaskForm):
    email = StringField('Email', validators=[DataRequired(), Email()])
    password = PasswordField('Password', validators=[DataRequired()])
    submit = SubmitField('Login')

class RegisterForm(FlaskForm):
    username = StringField('Username', validators=[DataRequired(), Length(min=3, max=80)])
    email = StringField('Email', validators=[DataRequired(), Email()])
    password = PasswordField('Password', validators=[DataRequired(), Length(min=6)])
    confirm = PasswordField('Confirm Password', validators=[DataRequired(), EqualTo('password')])
    submit = SubmitField('Register')

class BookForm(FlaskForm):
    title = StringField('Title', validators=[DataRequired(), Length(max=200)])
    author = StringField('Author', validators=[DataRequired(), Length(max=200)])
    stock = IntegerField('Stock', validators=[DataRequired(), NumberRange(min=0)])
    submit = SubmitField('Save')

class BookForm(FlaskForm):
    title = StringField('Judul Buku', validators=[DataRequired()])
    author = StringField('Nama Penulis', validators=[DataRequired()])
    stock = IntegerField('Jumlah Stok', validators=[DataRequired()])
    
    # Tambahkan field ini:
    cover = FileField('Cover Buku', validators=[
        FileAllowed(['jpg', 'png', 'webp'], 'Hanya gambar (JPG, PNG, WebP) yang diizinkan!')
    ])
    
    submit = SubmitField('Simpan')