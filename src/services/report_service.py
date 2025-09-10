from datetime import datetime
from src.models import Report, db

class ReportService:
    @staticmethod
    def create_report(form_data):
        """
        إنشاء تقرير جديد
        
        Args:
            form_data (dict): بيانات النموذج
            
        Returns:
            tuple: (نجاح, رسالة, كائن التقرير)
        """
        try:
            # إنشاء التقرير الجديد
            report = Report(
                case_id=form_data['case_id'],
                author_id=form_data['author_id'],
                report_type=form_data['report_type'],
                title=form_data['title'],
                content=form_data['content']
            )
            
            db.session.add(report)
            db.session.commit()
            
            return True, 'تم إنشاء التقرير بنجاح', report
            
        except Exception as e:
            db.session.rollback()
            return False, f'حدث خطأ: {str(e)}', None
    
    @staticmethod
    def update_report(report_id, form_data):
        """
        تحديث بيانات التقرير
        
        Args:
            report_id (int): معرّف التقرير
            form_data (dict): بيانات النموذج
            
        Returns:
            tuple: (نجاح, رسالة)
        """
        try:
            report = Report.query.get(report_id)
            
            if not report:
                return False, 'التقرير غير موجود'
            
            # تحديث البيانات
            report.report_type = form_data['report_type']
            report.title = form_data['title']
            report.content = form_data['content']
            report.last_updated = datetime.utcnow()
            
            db.session.commit()
            
            return True, 'تم تحديث التقرير بنجاح'
            
        except Exception as e:
            db.session.rollback()
            return False, f'حدث خطأ: {str(e)}'
    
    @staticmethod
    def delete_report(report_id):
        """
        حذف التقرير
        
        Args:
            report_id (int): معرّف التقرير
            
        Returns:
            tuple: (نجاح, رسالة)
        """
        try:
            report = Report.query.get(report_id)
            
            if not report:
                return False, 'التقرير غير موجود'
            
            db.session.delete(report)
            db.session.commit()
            
            return True, 'تم حذف التقرير بنجاح'
            
        except Exception as e:
            db.session.rollback()
            return False, f'حدث خطأ: {str(e)}'
    
    @staticmethod
    def search_reports(query):
        """
        البحث عن التقارير
        
        Args:
            query (str): عبارة البحث
            
        Returns:
            list: قائمة بالتقارير المطابقة
        """
        try:
            return Report.query.filter(
                Report.title.contains(query) |
                Report.content.contains(query)
            ).all()
            
        except Exception as e:
            return []
    
    @staticmethod
    def get_report_statistics():
        """
        الحصول على إحصائيات التقارير
        
        Returns:
            dict: إحصائيات التقارير
        """
        try:
            stats = db.session.query(
                Report.report_type,
                db.func.count(Report.id).label('count')
            ).group_by(Report.report_type).all()
            
            return {
                'total': Report.query.count(),
                'investigative': Report.query.filter_by(report_type='investigative').count(),
                'forensic': Report.query.filter_by(report_type='forensic').count(),
                'witness': Report.query.filter_by(report_type='witness').count(),
                'suspect': Report.query.filter_by(report_type='suspect').count(),
                'evidence': Report.query.filter_by(report_type='evidence').count(),
                'final': Report.query.filter_by(report_type='final').count(),
                'by_type': {report_type: count for report_type, count in stats}
            }
            
        except Exception as e:
            return {'error': str(e)}
