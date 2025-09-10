import re
from datetime import datetime

def validate_email(email):
    """
    التحقق من صحة البريد الإلكتروني
    
    Args:
        email (str): البريد الإلكتروني
        
    Returns:
        bool: صحة البريد الإلكتروني
    """
    pattern = r'^[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}$'
    return re.match(pattern, email) is not None

def validate_password(password):
    """
    التحقق من صحة كلمة المرور
    
    Args:
        password (str): كلمة المرور
        
    Returns:
        bool: صحة كلمة المرور
    """
    # يجب أن تحتوي على 8 أحرف على الأقل
    if len(password) < 8:
        return False
    
    # يجب أن تحتوي على حرف كبير
    if not re.search(r'[A-Z]', password):
        return False
    
    # يجب أن تحتوي على حرف صغير
    if not re.search(r'[a-z]', password):
        return False
    
    # يجب أن تحتوي على رقم
    if not re.search(r'\d', password):
        return False
    
    return True

def validate_phone(phone):
    """
    التحقق من صحة رقم الهاتف
    
    Args:
        phone (str): رقم الهاتف
        
    Returns:
        bool: صحة رقم الهاتف
    """
    pattern = r'^05[0-9]{8}$'
    return re.match(pattern, phone) is not None

def validate_id_number(id_number):
    """
    التحقق من صحة رقم الهوية
    
    Args:
        id_number (str): رقم الهوية
        
    Returns:
        bool: صحة رقم الهوية
    """
    pattern = r'^[1-9]\d{8}$'
    return re.match(pattern, id_number) is not None

def validate_case_number(case_number):
    """
    التحقق من صحة رقم القضية
    
    Args:
        case_number (str): رقم القضية
        
    Returns:
        bool: صحة رقم القضية
    """
    pattern = r'^[A-Z]{3}-\d{4}$'
    return re.match(pattern, case_number) is not None

def validate_date(date_str, date_format='%Y-%m-%d'):
    """
    التحقق من صحة التاريخ
    
    Args:
        date_str (str): التاريخ كنص
        date_format (str): صيغة التاريخ
        
    Returns:
        bool: صحة التاريخ
    """
    try:
        datetime.strptime(date_str, date_format)
        return True
    except ValueError:
        return False

def validate_file_extension(filename, allowed_extensions):
    """
    التحقق من صحة امتداد الملف
    
    Args:
        filename (str): اسم الملف
        allowed_extensions (list): الامتدادات المسموحة
        
    Returns:
        bool: صحة الامتداد
    """
    return '.' in filename and \
           filename.rsplit('.', 1)[1].lower() in allowed_extensions

def validate_file_size(file, max_size_mb=10):
    """
    التحقق من حجم الملف
    
    Args:
        file: الملف
        max_size_mb (int): الحجم الأقصى بالميجابايت
        
    Returns:
        bool: صحة الحجم
    """
    try:
        file.seek(0, 2)  # الانتقال إلى نهاية الملف
        file_size = file.tell()  # الحصول على حجم الملف
        file.seek(0)  # العودة إلى بداية الملف
        
        max_size_bytes = max_size_mb * 1024 * 1024
        return file_size <= max_size_bytes
        
    except Exception:
        return False
