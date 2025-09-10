from src.models import db

class EntityType:
    USER = 'user'
    CASE = 'case'
    SUSPECT = 'suspect'
    EVIDENCE = 'evidence'
    REPORT = 'report'
    DEPARTMENT = 'department'
    LOCATION = 'location'

class SystemSettings(db.Model):
    __tablename__ = 'system_settings'
    
    id = db.Column(db.Integer, primary_key=True)
    setting_key = db.Column(db.String(100), unique=True)
    setting_value = db.Column(db.Text)
    description = db.Column(db.String(200))
    last_updated = db.Column(db.DateTime, server_default=db.func.now())
    
    def __repr__(self):
        return f'<Setting {self.setting_key}>'
