from flask_sqlalchemy import SQLAlchemy
from flask_login import LoginManager

db = SQLAlchemy()
login_manager = LoginManager()
login_manager.login_view = 'auth.login'
login_manager.login_message = 'الرجاء تسجيل الدخول للوصول إلى هذه الصفحة'

from src.models.user import User
from src.models.case import Case, CaseStatus, CasePriority
from src.models.suspect import Suspect, SuspectStatus
from src.models.evidence import Evidence, EvidenceType
from src.models.report import Report, ReportType
from src.models.system import EntityType, SystemSettings
