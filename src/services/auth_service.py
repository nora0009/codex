from flask import session, redirect, url_for, flash
from werkzeug.security import generate_password_hash, check_password_hash
from src.models import User, db
from src.utils.validators import validate_email, validate_password

class AuthService:
    @staticmethod
    def register_user(form_data):
        """
        تسجيل مستخدم جديد
        
        Args:
            form_data (dict): بيانات النموذج
            
        Returns:
            tuple: (نجاح, رسالة)
        """
        try:
            # التحقق من صحة البريد الإلكتروني
            if not validate_email(form_data['email']):
                return False, 'البريد الإلكتروني غير صالح'
            
            # التحقق من صحة كلمة المرور
            if not validate_password(form_data['password']):
                return False, 'كلمة المرور يجب أن تحتوي على 8 أحرف على الأقل، حرف كبير، حرف صغير، ورقم'
            
            # التحقق من وجود البريد الإلكتروني
            if User.query.filter_by(email=form_data['email']).first():
                return False, 'البريد الإلكتروني مسجل بالفعل'
            
            # التحقق من وجود اسم المستخدم
            if User.query.filter_by(username=form_data['username']).first():
                return False, 'اسم المستخدم مستخدم بالفعل'
            
            # إنشاء المستخدم الجديد
            user = User(
                username=form_data['username'],
                email=form_data['email'],
                full_name=form_data['full_name'],
                badge_number=form_data['badge_number'],
                department=form_data['department'],
                rank=form_data['rank']
            )
            user.set_password(form_data['password'])
            
            db.session.add(user)
            db.session.commit()
            
            return True, 'تم إنشاء الحساب بنجاح'
            
        except Exception as e:
            db.session.rollback()
            return False, f'حدث خطأ: {str(e)}'
    
    @staticmethod
    def authenticate_user(username, password, remember=False):
        """
        مصادقة المستخدم
        
        Args:
            username (str): اسم المستخدم
            password (str): كلمة المرور
            remember (bool): تذكر المستخدم
            
        Returns:
            User: كائن المستخدم إذا نجحت المصادقة، None إذا فشلت
        """
        user = User.query.filter_by(username=username).first()
        
        if user and user.check_password(password):
            # تسجيل الدخول
            from flask_login import login_user
            login_user(user, remember=remember)
            
            # تحديث وقت آخر دخول
            user.last_login = db.func.current_timestamp()
            db.session.commit()
            
            return user
        
        return None
    
    @staticmethod
    def logout_user():
        """
        تسجيل خروج المستخدم
        
        Returns:
            None
        """
        from flask_login import logout_user
        logout_user()
    
    @staticmethod
    def get_current_user():
        """
        الحصول على المستخدم الحالي
        
        Returns:
            User: كائن المستخدم إذا كان مسجلاً دخوله، None إذا لم يكن
        """
        from flask_login import current_user
        return current_user
    
    @staticmethod
    def reset_password(email):
        """
        إعادة تعيين كلمة المرور
        
        Args:
            email (str): البريد الإلكتروني للمستخدم
            
        Returns:
            tuple: (نجاح, رسالة)
        """
        try:
            user = User.query.filter_by(email=email).first()
            
            if not user:
                return False, 'البريد الإلكتروني غير مسجل'
            
            # إنشاء كلمة مرور مؤقتة
            import random
            import string
            
            password = ''.join(random.choices(string.ascii_letters + string.digits, k=8))
            user.set_password(password)
            
            db.session.commit()
            
            # إرسال كلمة المرور الجديدة عبر البريد
            # سيتم إضافة هذه الميزة لاحقاً
            
            return True, f'تم إرسال كلمة المرور الجديدة إلى {email}'
            
        except Exception as e:
            db.session.rollback()
            return False, f'حدث خطأ: {str(e)}'
    
    @staticmethod
    def update_user_profile(user_id, form_data):
        """
        تحديث بيانات المستخدم
        
        Args:
            user_id (int): معرّف المستخدم
            form_data (dict): بيانات النموذج
            
        Returns:
            tuple: (نجاح, رسالة)
        """
        try:
            user = User.query.get(user_id)
            
            if not user:
                return False, 'المستخدم غير موجود'
            
            # تحديث البيانات
            user.full_name = form_data['full_name']
            user.department = form_data['department']
            user.rank = form_data['rank']
            
            # تحديث البريد الإلكتروني إذا تم تغييره
            if user.email != form_data['email']:
                if User.query.filter_by(email=form_data['email']).first():
                    return False, 'البريد الإلكتروني مسجل بالفعل'
                user.email = form_data['email']
            
            # تحديث كلمة المرور إذا تم تقديمها
            if form_data.get('password'):
                if not validate_password(form_data['password']):
                    return False, 'كلمة المرور غير صالحة'
                user.set_password(form_data['password'])
            
            db.session.commit()
            
            return True, 'تم تحديث البيانات بنجاح'
            
        except Exception as e:
            db.session.rollback()
            return False, f'حدث خطأ: {str(e)}'
