from datetime import datetime
from src.models import db

class ReportType:
    INVESTIGATIVE = 'investigative'
    FORENSIC = 'forensic'
    WITNESS = 'witness'
    SUSPECT = 'suspect'
    EVIDENCE = 'evidence'
    FINAL = 'final'

class Report(db.Model):
    __tablename__ = 'reports'
    
    id = db.Column(db.Integer, primary_key=True)
    case_id = db.Column(db.Integer, db.ForeignKey('cases.id'))
    author_id = db.Column(db.Integer, db.ForeignKey('users.id'))
    report_type = db.Column(db.String(20), default=ReportType.INVESTIGATIVE)
    title = db.Column(db.String(200))
    content = db.Column(db.Text)
    date_created = db.Column(db.DateTime, default=datetime.utcnow)
    last_updated = db.Column(db.DateTime, default=datetime.utcnow, onupdate=datetime.utcnow)
    
    def __repr__(self):
        return f'<Report {self.title}>'
