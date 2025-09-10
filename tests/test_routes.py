import unittest
from src import create_app, db
from src.models import User, Complaint, ProsecutionCase, DeviceCopy, WantedCoercive
from src.routes import auth_bp, complaints_bp, prosecution_bp, devices_bp, wanted_bp, reports_bp

class RoutesTestCase(unittest.TestCase):
    def setUp(self):
        """إعداد بيئة الاختبار"""
        self.app = create_app('testing')
        self.app_context = self.app.app_context()
        self.app_context.push()
        db.create_all()
        
        # إنشاء مستخدم للاختبار
        self.user = User(
            username='test_user',
            email='test@example.com',
            full_name='Test User',
            role='investigator',
            department='التحقيق الجنائي'
        )
        self.user.set_password('test_password')
        db.session.add(self.user)
        db.session.commit()
        
        # الحصول على العميل للاختبارات
        self.client = self.app.test_client()
    
    def tearDown(self):
        """تنظيف بيئة الاختبار"""
        db.session.remove()
        db.drop_all()
        self.app_context.pop()
    
    def test_login_logout(self):
        """اختبار تسجيل الدخول والخروج"""
        # اختبار تسجيل الدخول
        response = self.client.post('/auth/login', data=dict(
            username='test_user',
            password='test_password'
        ), follow_redirects=True)
        self.assertEqual(response.status_code, 200)
        self.assertIn('مرحباً بك', response.get_data(as_text=True))
        
        # اختبار تسجيل الخروج
        response = self.client.get('/auth/logout', follow_redirects=True)
        self.assertEqual(response.status_code, 200)
        self.assertIn('تم تسجيل الخروج بنجاح', response.get_data(as_text=True))
    
    def test_complaint_routes(self):
        """اختبار مسارات البلاغات"""
        # تسجيل الدخول
        self.client.post('/auth/login', data=dict(
            username='test_user',
            password='test_password'
        ))
        
        # اختبار إنشاء بلاغ
        response = self.client.post('/complaints/create', data=dict(
            complaint_number='TEST-001',
            reporter_name='مبلغ اختبار',
            accused_name='متهم اختبار',
            incident_type='theft',
            incident_date='2023-01-01',
            incident_location='مكان الاختبار',
            reporter_phone='0512345678',
            investigator_name='محقق اختبار'
        ), follow_redirects=True)
        self.assertEqual(response.status_code, 200)
        self.assertIn('تم إنشاء البلاغ بنجاح', response.get_data(as_text=True))
        
        # اختبار عرض قائمة البلاغات
        response = self.client.get('/complaints')
        self.assertEqual(response.status_code, 200)
        
        # اختبار عرض تفاصيل البلاغ
        complaint = Complaint.query.first()
        response = self.client.get(f'/complaints/{complaint.id}')
        self.assertEqual(response.status_code, 200)
        
        # اختبار تعديل البلاغ
        response = self.client.post(f'/complaints/{complaint.id}/edit', data=dict(
            complaint_number='TEST-002',
            reporter_name='مبلغ معدل',
            accused_name='متهم معدل'
        ), follow_redirects=True)
        self.assertEqual(response.status_code, 200)
        self.assertIn('تم تحديث البلاغ بنجاح', response.get_data(as_text=True))
        
        # اختبار حذف البلاغ
        response = self.client.post(f'/complaints/{complaint.id}/delete', follow_redirects=True)
        self.assertEqual(response.status_code, 200)
        self.assertIn('تم حذف البلاغ بنجاح', response.get_data(as_text=True))
    
    def test_prosecution_routes(self):
        """اختبار مسارات النيابة"""
        # تسجيل الدخول
        self.client.post('/auth/login', data=dict(
            username='test_user',
            password='test_password'
        ))
        
        # إنشاء بلاغ أولاً
        complaint = Complaint(
            complaint_number='TEST-001',
            reporter_name='مبلغ اختبار',
            accused_name='متهم اختبار',
            incident_type='theft',
            incident_date='2023-01-01',
            incident_location='مكان الاختبار',
            reporter_phone='0512345678',
            investigator_name='محقق اختبار',
            created_by=self.user.id
        )
        db.session.add(complaint)
        db.session.commit()
        
        # اختبار إنشاء قضية نيابية
        response = self.client.post('/prosecution/cases/add', data=dict(
            complaint_number='TEST-001',
            complaint_date='2023-01-01',
            reporter_name='مبلغ اختبار',
            accused_name='متهم اختبار',
            incident_type='theft',
            incident_date='2023-01-01',
            incident_location='مكان الاختبار',
            reporter_phone='0512345678',
            investigator_name='محقق اختبار',
            accused_address='عنوان اختبار',
            accused_country='السعودية',
            accused_phone='0512345678',
            accused_age=30,
            case_status='pending',
            accused_status='detained'
        ), follow_redirects=True)
        self.assertEqual(response.status_code, 200)
        self.assertIn('تم إضافة القضية بنجاح', response.get_data(as_text=True))
        
        # اختبار عرض قائمة القضايا
        response = self.client.get('/prosecution/cases')
        self.assertEqual(response.status_code, 200)
        
        # اختبار تعديل القضية
        case = ProsecutionCase.query.first()
        response = self.client.post(f'/prosecution/cases/{case.id}/edit', data=dict(
            complaint_number='TEST-002',
            reporter_name='مبلغ معدل',
            accused_name='متهم معدل',
            case_status='in_progress'
        ), follow_redirects=True)
        self.assertEqual(response.status_code, 200)
        self.assertIn('تم تحديث بيانات القضية بنجاح', response.get_data(as_text=True))
    
    def test_devices_routes(self):
        """اختبار مسارات الأجهزة"""
        # تسجيل الدخول
        self.client.post('/auth/login', data=dict(
            username='test_user',
            password='test_password'
        ))
        
        # اختبار إنشاء نسخة جهاز
        response = self.client.post('/devices/copies/create', data=dict(
            device_type='phone',
            device_number='TEST-001',
            copy_number='COPY-001',
            copy_status='active',
            notes='ملاحظات الاختبار'
        ), follow_redirects=True)
        self.assertEqual(response.status_code, 200)
        self.assertIn('تم إنشاء النسخة بنجاح', response.get_data(as_text=True))
        
        # اختبار عرض قائمة النسخ
        response = self.client.get('/devices/copies')
        self.assertEqual(response.status_code, 200)
        
        # اختبار إنشاء تقرير جهاز
        response = self.client.post('/devices/reports/create', data=dict(
            device_type='phone',
            device_number='TEST-001',
            report_type='technical',
            report_number='REPORT-001',
            report_status='draft',
            content='محتوى التقرير'
        ), follow_redirects=True)
        self.assertEqual(response.status_code, 200)
        self.assertIn('تم إنشاء التقرير بنجاح', response.get_data(as_text=True))
        
        # اختبار عرض قائمة التقارير
        response = self.client.get('/devices/reports')
        self.assertEqual(response.status_code, 200)
    
    def test_wanted_routes(self):
        """اختبار مسارات المطلوبين"""
        # تسجيل الدخول
        self.client.post('/auth/login', data=dict(
            username='test_user',
            password='test_password'
        ))
        
        # اختبار إنشاء أمر إلزامي
        response = self.client.post('/wanted/coercive/create', data=dict(
            accused_name='مطلوب اختبار',
            order_type='search',
            order_number='ORDER-001',
            order_date='2023-01-01',
            notes='ملاحظات الاختبار'
        ), follow_redirects=True)
        self.assertEqual(response.status_code, 200)
        self.assertIn('تم إنشاء الأمر بنجاح', response.get_data(as_text=True))
        
        # اختبار عرض قائمة الأوامر الإلزامية
        response = self.client.get('/wanted/coercive')
        self.assertEqual(response.status_code, 200)
        
        # اختبار إنشاء سجل مطلوب
        response = self.client.post('/wanted/records/create', data=dict(
            accused_name='مطلوب اختبار',
            record_type='criminal',
            record_number='RECORD-001',
            record_date='2023-01-01',
            notes='ملاحظات الاختبار'
        ), follow_redirects=True)
        self.assertEqual(response.status_code, 200)
        self.assertIn('تم إنشاء السجل بنجاح', response.get_data(as_text=True))
        
        # اختبار عرض قائمة السجلات
        response = self.client.get('/wanted/records')
        self.assertEqual(response.status_code, 200)
    
    def test_reports_routes(self):
        """اختبار مسارات التقارير"""
        # تسجيل الدخول
        self.client.post('/auth/login', data=dict(
            username='test_user',
            password='test_password'
        ))
        
        # اختبار تقرير إحصائيات البلاغات
        response = self.client.get('/reports/complaints')
        self.assertEqual(response.status_code, 200)
        
        # اختبار تقرير إحصائيات النيابة
        response = self.client.get('/reports/prosecution')
        self.assertEqual(response.status_code, 200)
        
        # اختبار تقرير إحصائيات الأجهزة
        response = self.client.get('/reports/devices')
        self.assertEqual(response.status_code, 200)
        
        # اختبار تقرير إحصائيات المطلوبين
        response = self.client.get('/reports/wanted')
        self.assertEqual(response.status_code, 200)

if __name__ == '__main__':
    unittest.main()
