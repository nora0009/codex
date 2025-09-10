from datetime import datetime
from src.models import db

class SuspectStatus:
    PERSON_OF_INTEREST = 'person_of_interest'
    SUSPECT = 'suspect'
    PERSON_OF_INTEREST = 'person_of_interest'
    CLEARED = 'cleared'
    IN_CUSTODY = 'in_custody'
    ESCAPED = 'escaped'

class Suspect(db.Model):
    __tablename__ = 'suspects'
    
    id = db.Column(db.Integer, primary_key=True)
    name = db.Column(db.String(100))
    alias = db.Column(db.String(100))
    date_of_birth = db.Column(db.Date)
    place_of_birth = db.Column(db.String(100))
    nationality = db.Column(db.String(50))
    id_number = db.Column(db.String(50))
    address = db.Column(db.String(200))
    phone = db.Column(db.String(20))
    email = db.Column(db.String(120))
    status = db.Column(db.String(20), default=SuspectStatus.PERSON_OF_INTEREST)
    notes = db.Column(db.Text)
    photo_path = db.Column(db.String(200))
    
    # العلاقات
    case_id = db.Column(db.Integer, db.ForeignKey('cases.id'))
    evidence = db.relationship('Evidence', backref='suspect', lazy='dynamic')
    
    def __repr__(self):
        return f'<Suspect {self.name}>'
