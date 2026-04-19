from flask import Flask
import os
from flask_login import LoginManager
from models import db, User, Book
from flask_wtf import CSRFProtect

def create_app():
    app = Flask(__name__)
    app.config['SECRET_KEY'] = 'muse-library-secret-key-change-in-production'
    basedir = os.path.abspath(os.path.dirname(__file__))
    db_path = os.path.join(basedir, 'instance', 'database.db')
    os.makedirs(os.path.dirname(db_path), exist_ok=True)
    app.config['SQLALCHEMY_DATABASE_URI'] = f'sqlite:///{db_path}'
    app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False
    csrf = CSRFProtect() 
    csrf.init_app(app)

    db.init_app(app)

    login_manager = LoginManager()
    login_manager.login_view = 'auth.login'
    login_manager.login_message = 'Silakan login terlebih dahulu.'
    login_manager.login_message_category = 'warning'
    login_manager.init_app(app)

    @login_manager.user_loader
    def load_user(user_id):
        return User.query.get(int(user_id))

    from routes.auth import auth_bp
    from routes.main import main_bp
    from routes.admin import admin_bp
    app.register_blueprint(auth_bp)
    app.register_blueprint(main_bp)
    app.register_blueprint(admin_bp)

    return app

def seed_data(app):
    with app.app_context():
        db.create_all()
        if not User.query.first():
            admin = User(username='admin', email='admin@muse.com', role='admin')
            admin.set_password('admin123')
            user = User(username='user1', email='user1@muse.com', role='user')
            user.set_password('user123')
            db.session.add_all([admin, user])

            books = [
                Book(title='Laskar Pelangi', author='Andrea Hirata', stock=5),
                Book(title='Bumi Manusia', author='Pramoedya Ananta Toer', stock=3),
                Book(title='Filosofi Teras', author='Henry Manampiring', stock=7),
                Book(title='Atomic Habits', author='James Clear', stock=4),
                Book(title='Sapiens', author='Yuval Noah Harari', stock=2),
                Book(title='Sang Pemimpi', author='Andrea Hirata', stock=6),
            ]
            db.session.add_all(books)
            db.session.commit()
            print('Seed data berhasil ditambahkan!')

if __name__ == '__main__':
    app = create_app()
    seed_data(app)
    app.run(debug=True)
