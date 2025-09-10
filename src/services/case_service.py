from datetime import datetime
from src.models import Case, db
from src.utils.validators import validate_case_number

class CaseService:
    @staticmethod
    def create_case(form_data):
        """
        إنشاء قضية جديدة
        
        Args:
            form_data (dict): بيانات النموذج
            
        Returns:
            tuple: (نجاح, رسالة, كائن القضية)
        """
        try:
            # التحقق من رقم القضية
            if not validate_case_number(form_data['case_number']):
                return False, 'رقم القضية غير صالح', None
            
            # التحقق من وجود رقم القضية مسبقاً
            if Case.query.filter_by(case_number=form_data['case_number']).first():
                return False, 'رقم القضية مسجل بالفعل', None
            
            # إنشاء القضية الجديدة
            case = Case(
                case_number=form_data['case_number'],
                title=form_data['title'],
                description=form_data['description'],
                status=form_data['status'],
                priority=form_data['priority'],
                location=form_data['location'],
                jurisdiction=form_data['jurisdiction'],
                department=form_data['department']
            )
            
            db.session.add(case)
            db.session.commit()
            
            return True, 'تم إنشاء القضية بنجاح', case
            
        except Exception as e:
            db.session.rollback()
            return False, f'حدث خطأ: {str(e)}', None
    
    @staticmethod
    def update_case(case_id, form_data):
        """
        تحديث بيانات القضية
        
        Args:
            case_id (int): معرّف القضية
            form_data (dict): بيانات النموذج
            
        Returns:
            tuple: (نجاح, رسالة)
        """
        try:
            case = Case.query.get(case_id)
            
            if not case:
                return False, 'القضية غير موجودة'
            
            # التحقق من رقم القضية إذا تم تغييره
            if case.case_number != form_data['case_number']:
                if not validate_case_number(form_data['case_number']):
                    return False, 'رقم القضية غير صالح'
                if Case.query.filter_by(case_number=form_data['case_number']).first():
                    return False, 'رقم القضية مسجل بالفعل'
            
            # تحديث البيانات
            case.case_number = form_data['case_number']
            case.title = form_data['title']
            case.description = form_data['description']
            case.status = form_data['status']
            case.priority = form_data['priority']
            case.location = form_data['location']
            case.jurisdiction = form_data['jurisdiction']
            case.department = form_data['department']
            
            # تحديث تاريخ الإغلاق إذا تم تغيير الحالة إلى مغلقة
            if form_data['status'] == 'closed' and case.status != 'closed':
                case.date_closed = datetime.utcnow()
            elif form_data['status'] != 'closed' and case.status == 'closed':
                case.date_closed = None
            
            db.session.commit()
            
            return True, 'تم تحديث القضية بنجاح'
            
        except Exception as e:
            db.session.rollback()
            return False, f'حدث خطأ: {str(e)}'
    
    @staticmethod
    def delete_case(case_id):
        """
        حذف القضية
        
        Args:
            case_id (int): معرّف القضية
            
        Returns:
            tuple: (نجاح, رسالة)
        """
        try:
            case = Case.query.get(case_id)
            
            if not case:
                return False, 'القضية غير موجودة'
            
            db.session.delete(case)
            db.session.commit()
            
            return True, 'تم حذف القضية بنجاح'
            
        except Exception as e:
            db.session.rollback()
            return False, f'حدث خطأ: {str(e)}'
    
    @staticmethod
    def get_case_statistics():
        """
        الحصول على إحصائيات القضايا
        
        Returns:
            dict: إحصائيات القضايا
        """
        try:
            stats = db.session.query(
                Case.status,
                db.func.count(Case.id).label('count')
            ).group_by(Case.status).all()
            
            return {
                'total': Case.query.count(),
                'open': Case.query.filter_by(status='open').count(),
                'in_progress': Case.query.filter_by(status='in_progress').count(),
                'closed': Case.query.filter_by(status='closed').count(),
                'cold': Case.query.filter_by(status='cold').count(),
                'archived': Case.query.filter_by(status='archived').count(),
                'by_status': {status: count for status, count in stats}
            }
            
        except Exception as e:
            return {'error': str(e)}
    
    @staticmethod
    def search_cases(query):
        """
        البحث عن القضايا
        
        Args:
            query (str): عبارة البحث
            
        Returns:
            list: قائمة بالقضايا المطابقة
        """
        try:
            return Case.query.filter(
                Case.case_number.contains(query) |
                Case.title.contains(query) |
                Case.description.contains(query)
            ).all()
            
        except Exception as e:
            return []
