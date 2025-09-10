import unittest
from src import create_app, db
from src.models import User, Complaint, ProsecutionCase, DeviceCopy, WantedCoercive
from src.services import AuthService, ComplaintService, ProsecutionService, DeviceService, WantedService

class ServicesTestCase(unittest.TestCase):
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
    
    def tearDown(self):
        """تنظيف بيئة الاختبار"""
        db.session.remove()
        db.drop_all()
        self.app_context.pop()
    
    def test_auth_service(self):
        """اختبار خدمة المصادقة"""
        # اختبار تسجيل الدخول الناجح
        success, message, user = AuthService.authenticate_user('test_user', 'test_password')
        self.assertTrue(success)
        self.assertIsNotNone(user)
        self.assertEqual(user.username, 'test_user')
        
        # اختبار تسجيل الدخول الفاشل
        success, message, user = AuthService.authenticate_user('wrong_user', 'wrong_password')
        self.assertFalse(success)
        self.assertIsNone(user)
        
        # اختبار تحديث الملف الشخصي
        success, message = AuthService.update_user_profile(
            self.user.id,
            {
                'full_name': 'Test User Updated',
                'department': 'قسم جديد'
            }
        )
        self.assertTrue(success)
        self.assertEqual(self.user.full_name, 'Test User Updated')
        self.assertEqual(self.user.department, 'قسم جديد')
    
    def test_complaint_service(self):
        """اختبار خدمة البلاغات"""
        # اختبار إنشاء بلاغ
        success, message, complaint = ComplaintService.create_complaint({
            'complaint_number': 'TEST-001',
            'reporter_name': 'مبلغ اختبار',
            'accused_name': 'متهم اختبار',
            'incident_type': 'theft',
            'incident_date': '2023-01-01',
            'incident_location': 'مكان الاختبار',
            'reporter_phone': '0512345678',
            'investigator_name': 'محقق اختبار'
        })
        self.assertTrue(success)
        self.assertIsNotNone(complaint)
        self.assertEqual(complaint.complaint_number, 'TEST-001')
        
        # اختبار تحديث البلاغ
        success, message = ComplaintService.update_complaint(
            complaint.id,
            {
                'complaint_number': 'TEST-002',
                'reporter_name': 'مبلغ معدل'
            }
        )
        self.assertTrue(success)
        self.assertEqual(complaint.complaint_number, 'TEST-002')
        
        # اختبار حذف البلاغ
        success, message = ComplaintService.delete_complaint(complaint.id)
        self.assertTrue(success)
        
        # اختبار البحث عن البلاغات
        complaints = ComplaintService.search_complaints('مبلغ')
        self.assertEqual(len(complaints), 0)  # تم حذف البلاغ
        
        # اختبار إحصائيات البلاغات
        stats = ComplaintService.get_complaint_statistics()
        self.assertIn('total', stats)
        self.assertIn('by_type', stats)
    
    def test_prosecution_service(self):
        """اختبار خدمة النيابة"""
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
        success, message, case = ProsecutionService.create_prosecution_case({
            'complaint_id': complaint.id,
            'case_number': 'CASE-001',
            'case_date': '2023-01-01',
            'reporter_name': 'مبلغ اختبار',
            'accused_name': 'متهم اختبار',
            'incident_type': 'theft',
            'incident_date': '2023-01-01',
            'incident_location': 'مكان الاختبار',
            'reporter_phone': '0512345678',
            'investigator_name': 'محقق اختبار',
            'accused_address': 'عنوان اختبار',
            'accused_country': 'السعودية',
            'accused_phone': '0512345678',
            'accused_age': 30,
            'case_status': 'pending',
            'accused_status': 'detained'
        })
        self.assertTrue(success)
        self.assertIsNotNone(case)
        self.assertEqual(case.case_number, 'CASE-001')
        
        # اختبار تحديث القضية
        success, message = ProsecutionService.update_prosecution_case(
            case.id,
            {
                'case_number': 'CASE-002',
                'case_status': 'in_progress'
            }
        )
        self.assertTrue(success)
        self.assertEqual(case.case_number, 'CASE-002')
        
        # اختبار حذف القضية
        success, message = ProsecutionService.delete_prosecution_case(case.id)
        self.assertTrue(success)
        
        # اختبار إحصائيات القضايا
        stats = ProsecutionService.get_prosecution_statistics()
        self.assertIn('total', stats)
        self.assertIn('by_status', stats)
    
    def test_device_service(self):
        """اختبار خدمة الأجهزة"""
        # اختبار إنشاء نسخة جهاز
        success, message, copy = DeviceService.create_device_copy({
            'device_type': 'phone',
            'device_number': 'TEST-001',
            'copy_number': 'COPY-001',
            'copy_status': 'active',
            'notes': 'ملاحظات الاختبار'
        })
        self.assertTrue(success)
        self.assertIsNotNone(copy)
        self.assertEqual(copy.copy_number, 'COPY-001')
        
        # اختبار تحديث النسخة
        success, message = DeviceService.update_device_copy(
            copy.id,
            {
                'copy_number': 'COPY-002',
                'copy_status': 'maintenance'
            }
        )
        self.assertTrue(success)
        self.assertEqual(copy.copy_number, 'COPY-002')
        
        # اختبار حذف النسخة
        success, message = DeviceService.delete_device_copy(copy.id)
        self.assertTrue(success)
        
        # اختبار إنشاء تقرير جهاز
        success, message, report = DeviceService.create_device_report({
            'device_type': 'phone',
            'device_number': 'TEST-001',
            'report_type': 'technical',
            'report_number': 'REPORT-001',
            'report_status': 'draft',
            'content': 'محتوى التقرير'
        })
        self.assertTrue(success)
        self.assertIsNotNone(report)
        self.assertEqual(report.report_number, 'REPORT-001')
        
        # اختبار إحصائيات الأجهزة
        stats = DeviceService.get_device_statistics()
        self.assertIn('total_copies', stats)
        self.assertIn('by_type', stats)
    
    def test_wanted_service(self):
        """اختبار خدمة المطلوبين"""
        # اختبار إنشاء أمر إلزامي
        success, message, coercive = WantedService.create_coercive_order({
            'accused_name': 'مطلوب اختبار',
            'order_type': 'search',
            'order_number': 'ORDER-001',
            'order_date': '2023-01-01',
            'notes': 'ملاحظات الاختبار'
        })
        self.assertTrue(success)
        self.assertIsNotNone(coercive)
        self.assertEqual(coercive.order_number, 'ORDER-001')
        
        # اختبار تحديث الأمر
        success, message = WantedService.update_coercive_order(
            coercive.id,
            {
                'order_number': 'ORDER-002',
                'order_status': 'active'
            }
        )
        self.assertTrue(success)
        self.assertEqual(coercive.order_number, 'ORDER-002')
        
        # اختبار إنشاء سجل مطلوب
        success, message, record = WantedService.create_wanted_record({
            'accused_name': 'مطلوب اختبار',
            'record_type': 'criminal',
            'record_number': 'RECORD-001',
            'record_date': '2023-01-01',
            'notes': 'ملاحظات الاختبار'
        })
        self.assertTrue(success)
        self.assertIsNotNone(record)
        self.assertEqual(record.record_number, 'RECORD-001')
        
        # اختبار إحصائيات المطلوبين
        stats = WantedService.get_wanted_statistics()
        self.assertIn('total_coercive', stats)
        self.assertIn('total_records', stats)

if __name__ == '__main__':
    unittest.main()
