from src.routes.main import main_bp
from src.routes.auth import auth_bp
from src.routes.cases import cases_bp
from src.routes.suspects import suspects_bp
from src.routes.evidence import evidence_bp
from src.routes.reports import reports_bp

__all__ = ['main_bp', 'auth_bp', 'cases_bp', 'suspects_bp', 'evidence_bp', 'reports_bp']
