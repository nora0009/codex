from datetime import datetime
from src.models import db

class CaseStatus:
    OPEN = 'open'
    IN_PROGRESS = 'in_progress'
    CLOSED = 'closed'
    COLD = 'cold'
    ARCHIVED = 'archived'

class CasePriority:
    LOW = 'low'
    MEDIUM = 'medium'
    HIGH = 'high'
    URGENT = 'urgent'

class Case(db.Model):
    __tablename__ = 'cases'
    
    id = db.Column(db.Integer, primary_key=True)
    case_number = db.Column(db.String(50), unique=True, index=True)
    title = db.Column(db.String(200))
    description = db.Column(db.Text)
    status = db.Column(db.String(20), default=CaseStatus.OPEN)
    priority = db.Column(db.String(20), default=CasePriority.MEDIUM)
    date_opened = db.Column(db.DateTime, default=datetime.utcnow)
    date_closed = db.Column(db.DateTime)
    location = db.Column(db.String(200))
    jurisdiction = db.Column(db.String(100))
    department = db.Column(db.String(100))
    
    # العلاقات
    investigator_id = db.Column(db.Integer, db.ForeignKey('users.id'))
    suspects = db.relationship('Suspect', backref='case', lazy='dynamic')
    evidence = db.relationship('Evidence', backref='case', lazy='dynamic')
    reports = db.relationship('Report', backref='case', lazy='dynamic')
    
    def __repr__(self):
        return f'<Case {self.case_number}>'
