from datetime import datetime
from werkzeug.security import generate_password_hash, check_password_hash
from flask_login import UserMixin
from src.models import db, login_manager

class UserRole:
    ADMIN = 'admin'
    INVESTIGATOR = 'investigator'
    ANALYST = 'analyst'
    SUPERVISOR = 'supervisor'

class User(UserMixin, db.Model):
    __tablename__ = 'users'
    
    id = db.Column(db.Integer, primary_key=True)
    username = db.Column(db.String(64), unique=True, index=True)
    email = db.Column(db.String(120), unique=True, index=True)
    password_hash = db.Column(db.String(128))
    role = db.Column(db.String(20), default=UserRole.INVESTIGATOR)
    full_name = db.Column(db.String(120))
    badge_number = db.Column(db.String(20), unique=True)
    department = db.Column(db.String(64))
    rank = db.Column(db.String(64))
    is_active = db.Column(db.Boolean, default=True)
    created_at = db.Column(db.DateTime, default=datetime.utcnow)
    last_login = db.Column(db.DateTime)
    test_field = db.Column(db.String(10))
    # العلاقات
    cases = db.relationship('Case', backref='investigator', lazy='dynamic')
    reports = db.relationship('Report', backref='author', lazy='dynamic')
    
    def set_password(self, password):
        self.password_hash = generate_password_hash(password)
    
    def check_password(self, password):
        return check_password_hash(self.password_hash, password)
    
    def is_admin(self):
        return self.role == UserRole.ADMIN
    
    def is_investigator(self):
        return self.role == UserRole.INVESTIGATOR
    
    def is_analyst(self):
        return self.role == UserRole.ANALYST
    
    def is_supervisor(self):
        return self.role == UserRole.SUPERVISOR
    
    def __repr__(self):
        return f'<User {self.username}>'

@login_manager.user_loader
def load_user(user_id):
    return User.query.get(int(user_id))
