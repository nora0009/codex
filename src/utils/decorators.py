from functools import wraps
from flask import redirect, url_for, flash, abort
from flask_login import current_user

def login_required(f):
    """
    ديكور للتأكد من تسجيل دخول المستخدم
    """
    @wraps(f)
    def decorated_function(*args, **kwargs):
        if not current_user.is_authenticated:
            flash('الرجاء تسجيل الدخول للوصول إلى هذه الصفحة', 'warning')
            return redirect(url_for('auth.login'))
        return f(*args, **kwargs)
    return decorated_function

def role_required(*roles):
    """
    ديكور للتحقق من صلاحيات المستخدم
    """
    def decorator(f):
        @wraps(f)
        def decorated_function(*args, **kwargs):
            if not current_user.is_authenticated:
                flash('الرجاء تسجيل الدخول للوصول إلى هذه الصفحة', 'warning')
                return redirect(url_for('auth.login'))
            
            if current_user.role not in roles:
                flash('ليس لديك الصلاحية اللازمة للوصول إلى هذه الصفحة', 'danger')
                return redirect(url_for('main.dashboard'))
            
            return f(*args, **kwargs)
        return decorated_function
    return decorator

def admin_required(f):
    """
    ديكور للتأكد من أن المستخدم مشرف
    """
    @wraps(f)
    def decorated_function(*args, **kwargs):
        if not current_user.is_authenticated:
            flash('الرجاء تسجيل الدخول للوصول إلى هذه الصفحة', 'warning')
            return redirect(url_for('auth.login'))
        
        if not current_user.is_admin():
            flash('ليس لديك الصلاحية اللازمة للوصول إلى هذه الصفحة', 'danger')
            return redirect(url_for('main.dashboard'))
        
        return f(*args, **kwargs)
    return decorated_function

def case_access_required(f):
    """
    ديكور للتحقق من صلاحية الوصول إلى القضية
    """
    @wraps(f)
    def decorated_function(case_id, *args, **kwargs):
        if not current_user.is_authenticated:
            flash('الرجاء تسجيل الدخول للوصول إلى هذه الصفحة', 'warning')
            return redirect(url_for('auth.login'))
        
        from src.models import Case
        case = Case.query.get_or_404(case_id)
        
        # التحقق من صلاحية الوصول
        if (current_user.role != 'admin' and 
            current_user.id != case.investigator_id and 
            current_user.department != case.department):
            flash('ليس لديك الصلاحية اللازمة للوصول إلى هذه القضية', 'danger')
            return redirect(url_for('main.dashboard'))
        
        return f(case_id, *args, **kwargs)
    return decorated_function
