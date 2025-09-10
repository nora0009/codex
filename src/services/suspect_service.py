from src.models import Suspect, db
from src.utils.validators import validate_id_number, validate_phone

class SuspectService:
    @staticmethod
    def create_suspect(form_data):
        """
        إنشاء ملف متهم جديد
        
        Args:
            form_data (dict): بيانات النموذج
            
        Returns:
            tuple: (نجاح, رسالة, كائن المتهم)
        """
        try:
            # التحقق من رقم الهوية إذا تم تقديمه
            if form_data.get('id_number'):
                if not validate_id_number(form_data['id_number']):
                    return False, 'رقم الهوية غير صالح', None
                if Suspect.query.filter_by(id_number=form_data['id_number']).first():
                    return False, 'رقم الهوية مسجل بالفعل', None
            
            # التحقق من رقم الهاتف إذا تم تقديمه
            if form_data.get('phone'):
                if not validate_phone(form_data['phone']):
                    return False, 'رقم الهاتف غير صالح', None
            
            # إنشاء الملف الجديد
            suspect = Suspect(
                name=form_data['name'],
                alias=form_data.get('alias'),
                date_of_birth=form_data.get('date_of_birth'),
                place_of_birth=form_data.get('place_of_birth'),
                nationality=form_data.get('nationality'),
                id_number=form_data.get('id_number'),
                address=form_data.get('address'),
                phone=form_data.get('phone'),
                email=form_data.get('email'),
                status=form_data['status'],
                notes=form_data.get('notes')
            )
            
            db.session.add(suspect)
            db.session.commit()
            
            return True, 'تم إنشاء ملف المتهم بنجاح', suspect
            
        except Exception as e:
            db.session.rollback()
            return False, f'حدث خطأ: {str(e)}', None
    
    @staticmethod
    def update_suspect(suspect_id, form_data):
        """
        تحديث بيانات المتهم
        
        Args:
            suspect_id (int): معرّف المتهم
            form_data (dict): بيانات النموذج
            
        Returns:
            tuple: (نجاح, رسالة)
        """
        try:
            suspect = Suspect.query.get(suspect_id)
            
            if not suspect:
                return False, 'المتهم غير موجود'
            
            # التحقق من رقم الهوية إذا تم تغييره
            if suspect.id_number != form_data.get('id_number'):
                if form_data.get('id_number'):
                    if not validate_id_number(form_data['id_number']):
                        return False, 'رقم الهوية غير صالح'
                    if Suspect.query.filter_by(id_number=form_data['id_number']).first():
                        return False, 'رقم الهوية مسجل بالفعل'
            
            # التحقق من رقم الهاتف إذا تم تغييره
            if suspect.phone != form_data.get('phone'):
                if form_data.get('phone'):
                    if not validate_phone(form_data['phone']):
                        return False, 'رقم الهاتف غير صالح'
            
            # تحديث البيانات
            suspect.name = form_data['name']
            suspect.alias = form_data.get('alias')
            suspect.date_of_birth = form_data.get('date_of_birth')
            suspect.place_of_birth = form_data.get('place_of_birth')
            suspect.nationality = form_data.get('nationality')
            suspect.id_number = form_data.get('id_number')
            suspect.address = form_data.get('address')
            suspect.phone = form_data.get('phone')
            suspect.email = form_data.get('email')
            suspect.status = form_data['status']
            suspect.notes = form_data.get('notes')
            
            db.session.commit()
            
            return True, 'تم تحديث ملف المتهم بنجاح'
            
        except Exception as e:
            db.session.rollback()
            return False, f'حدث خطأ: {str(e)}'
    
    @staticmethod
    def delete_suspect(suspect_id):
        """
        حذف ملف المتهم
        
        Args:
            suspect_id (int): معرّف المتهم
            
        Returns:
            tuple: (نجاح, رسالة)
        """
        try:
            suspect = Suspect.query.get(suspect_id)
            
            if not suspect:
                return False, 'المتهم غير موجود'
            
            db.session.delete(suspect)
            db.session.commit()
            
            return True, 'تم حذف ملف المتهم بنجاح'
            
        except Exception as e:
            db.session.rollback()
            return False, f'حدث خطأ: {str(e)}'
    
    @staticmethod
    def search_suspects(query):
        """
        البحث عن المتهمين
        
        Args:
            query (str): عبارة البحث
            
        Returns:
            list: قائمة بالمتهمين المطابقين
        """
        try:
            return Suspect.query.filter(
                Suspect.name.contains(query) |
                Suspect.alias.contains(query) |
                Suspect.id_number.contains(query) |
                Suspect.phone.contains(query) |
                Suspect.email.contains(query)
            ).all()
            
        except Exception as e:
            return []
    
    @staticmethod
    def get_suspect_statistics():
        """
        الحصول على إحصائيات المتهمين
        
        Returns:
            dict: إحصائيات المتهمين
        """
        try:
            stats = db.session.query(
                Suspect.status,
                db.func.count(Suspect.id).label('count')
            ).group_by(Suspect.status).all()
            
            return {
                'total': Suspect.query.count(),
                'in_custody': Suspect.query.filter_by(status='in_custody').count(),
                'suspect': Suspect.query.filter_by(status='suspect').count(),
                'person_of_interest': Suspect.query.filter_by(status='person_of_interest').count(),
                'cleared': Suspect.query.filter_by(status='cleared').count(),
                'escaped': Suspect.query.filter_by(status='escaped').count(),
                'by_status': {status: count for status, count in stats}
            }
            
        except Exception as e:
            return {'error': str(e)}
