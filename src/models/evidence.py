from datetime import datetime
from src.models import db

class EvidenceType:
    PHYSICAL = 'physical'
    DIGITAL = 'digital'
    DOCUMENT = 'document'
    TESTIMONY = 'testimony'
    OTHER = 'other'

class Evidence(db.Model):
    __tablename__ = 'evidence'
    
    id = db.Column(db.Integer, primary_key=True)
    case_id = db.Column(db.Integer, db.ForeignKey('cases.id'))
    suspect_id = db.Column(db.Integer, db.ForeignKey('suspects.id'), nullable=True)
    evidence_number = db.Column(db.String(50), unique=True)
    type = db.Column(db.String(20), default=EvidenceType.PHYSICAL)
    description = db.Column(db.Text)
    location_found = db.Column(db.String(200))
    date_found = db.Column(db.DateTime, default=datetime.utcnow)
    chain_of_custody = db.Column(db.Text)
    storage_location = db.Column(db.String(200))
    photo_path = db.Column(db.String(200))
    notes = db.Column(db.Text)
    
    def __repr__(self):
        return f'<Evidence {self.evidence_number}>'
