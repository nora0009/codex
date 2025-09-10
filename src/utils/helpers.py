import secrets
import string
from datetime import datetime
from flask import current_app

def generate_id(prefix='', length=8):
    """
    إنشاء معرف فريد
    
    Args:
        prefix (str): بادئة المعرف
        length (int): طول المعيد بعد البادئة
        
    Returns:
        str: المعيد الفريد
    """
    chars = string.ascii_letters + string.digits
    return prefix + ''.join(secrets.choice(chars) for _ in range(length))

def format_date(date):
    """
    تنسيق التاريخ
    
    Args:
        date (datetime): التاريخ
        
    Returns:
        str: التاريخ المنسق
    """
    if not date:
        return ''
    
    if isinstance(date, datetime):
        return date.strftime('%Y-%m-%d %H:%M')
    return date

def format_currency(amount):
    """
    تنسيق العملة
    
    Args:
        amount (float): المبلغ
        
    Returns:
        str: المبلغ المنسق
    """
    return f"{amount:,.2f} ر.س"

def generate_report_number():
    """
    إنشاء رقم تقرير فريد
    
    Returns:
        str: رقم التقرير
    """
    prefix = current_app.config.get('REPORT_NUMBER_PREFIX', 'REP')
    return generate_id(prefix, 6)

def generate_case_number():
    """
    إنشاء رقم قضية فريد
    
    Returns:
        str: رقم القضية
    """
    prefix = current_app.config.get('CASE_NUMBER_PREFIX', 'CASE')
    year = datetime.now().year
    return f"{prefix}-{year}-{generate_id('', 4)}"

def create_thumbnail(image_path, size=(200, 200)):
    """
    إنشاء مصغرة للصورة
    
    Args:
        image_path (str): مسار الصورة
        size (tuple): حجم المصغرة
        
    Returns:
        str: مسار المصغرة
    """
    try:
        from PIL import Image
        
        # إنشاء اسم الملف للمصغرة
        filename = os.path.basename(image_path)
        thumbnail_path = os.path.join(
            os.path.dirname(image_path),
            f"thumb_{filename}"
        )
        
        # إنشاء المصغرة
        image = Image.open(image_path)
        image.thumbnail(size)
        image.save(thumbnail_path)
        
        return thumbnail_path
        
    except Exception as e:
        current_app.logger.error(f"Error creating thumbnail: {str(e)}")
        return None

def send_email(to, subject, template, **kwargs):
    """
    إرسال بريد إلكتروني
    
    Args:
        to (str): عنوان البريد الإلكتروني
        subject (str): موضوع البريد
        template (str): قالب البريد
        **kwargs: المتغيرات للقالب
        
    Returns:
        bool: نجاح الإرسال
    """
    try:
        from flask_mail import Message
        from src import mail
        
        msg = Message(
            subject,
            recipients=[to],
            html=template,
            sender=current_app.config['MAIL_DEFAULT_SENDER']
        )
        
        mail.send(msg)
        return True
        
    except Exception as e:
        current_app.logger.error(f"Error sending email: {str(e)}")
        return False

def create_notification(user_id, message, type='info'):
    """
    إنشاء إشعار للمستخدم
    
    Args:
        user_id (int): معرّف المستخدم
        message (str): محتوى الإشعار
        type (str): نوع الإشعار
        
    Returns:
        bool: نجاح الإنشاء
    """
    try:
        from src.models import Notification
        
        notification = Notification(
            user_id=user_id,
            message=message,
            type=type
        )
        
        db.session.add(notification)
        db.session.commit()
        
        return True
        
    except Exception as e:
        db.session.rollback()
        current_app.logger.error(f"Error creating notification: {str(e)}")
        return False
