
## المرحلة الثانية عشر: الاختبارات

### 12.1 إعداد اختبارات النماذج `tests/test_models.py`

```python
import unittest
from datetime import datetime
from src import create_app, db
from src.models import User, Case, Suspect, Evidence, Report

class ModelsTestCase(unittest.TestCase):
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
            badge_number='12345',
            department='التحقيق الجنائي',
            rank='ملازم'
        )
        self.user.set_password('test_password')
        db.session.add(self.user)
        db.session.commit()
    
    def tearDown(self):
        """تنظيف بيئة الاختبار"""
        db.session.remove()
        db.drop_all()
        self.app_context.pop()
    
    def test_user_model(self):
        """اختبار نموذج المستخدم"""
        # التحقق من إنشاء المستخدم
        self.assertEqual(self.user.username, 'test_user')
        self.assertEqual(self.user.email, 'test@example.com')
        self.assertEqual(self.user.full_name, 'Test User')
        
        # التحقق من كلمة المرور
        self.assertTrue(self.user.check_password('test_password'))
        self.assertFalse(self.user.check_password('wrong_password'))
        
        # التحقق من الأدوار
        self.assertFalse(self.user.is_admin())
        self.assertTrue(self.user.is_investigator())
    
    def test_case_model(self):
        """اختبار نموذج القضية"""
        # إنشاء قضية
        case = Case(
            case_number='CASE-2023-0001',
            title='قضية اختبار',
            description='وصف القضية',
            status='open',
            priority='high',
            location='الرياض',
            jurisdiction='شرطة الرياض',
            department='التحقيق الجنائي',
            investigator_id=self.user.id
        )
        db.session.add(case)
        db.session.commit()
        
        # التحقق من إنشاء القضية
        self.assertEqual(case.case_number, 'CASE-2023-0001')
        self.assertEqual(case.title, 'قضية اختبار')
        self.assertEqual(case.status, 'open')
        self.assertEqual(case.priority, 'high')
        self.assertEqual(case.investigator_id, self.user.id)
        
        # التحقق من العلاقة بالمستخدم
        self.assertEqual(case.investigator.username, 'test_user')
    
    def test_suspect_model(self):
        """اختبار نموذج المتهم"""
        # إنشاء قضية
        case = Case(
            case_number='CASE-2023-0001',
            title='قضية اختبار',
            status='open',
            investigator_id=self.user.id
        )
        db.session.add(case)
        db.session.commit()
        
        # إنشاء متهم
        suspect = Suspect(
            name='متهم اختبار',
            alias='اسم مستعار',
            date_of_birth=datetime(1990, 1, 1).date(),
            place_of_birth='الرياض',
            nationality='سعودي',
            id_number='1234567890',
            address='عنوان اختبار',
            phone='0512345678',
            email='test@example.com',
            status='suspect',
            notes='ملاحظات اختبار',
            case_id=case.id
        )
        db.session.add(suspect)
        db.session.commit()
        
        # التحقق من إنشاء المتهم
        self.assertEqual(suspect.name, 'متهم اختبار')
        self.assertEqual(suspect.alias, 'اسم مستعار')
        self.assertEqual(suspect.status, 'suspect')
        self.assertEqual(suspect.case_id, case.id)
        
        # التحقق من العلاقة بالقضية
        self.assertEqual(suspect.case.case_number, 'CASE-2023-0001')
    
    def test_evidence_model(self):
        """اختبار نموذج الدليل"""
        # إنشاء قضية ومتهم
        case = Case(
            case_number='CASE-2023-0001',
            title='قضية اختبار',
            status='open',
            investigator_id=self.user.id
        )
        suspect = Suspect(
            name='متهم اختبار',
            case_id=case.id
        )
        db.session.add(case)
        db.session.add(suspect)
        db.session.commit()
        
        # إنشاء دليل
        evidence = Evidence(
            evidence_number='EVI-2023-0001',
            type='physical',
            description='دليل اختبار',
            location_found='مكان العثور',
            date_found=datetime.utcnow(),
            chain_of_custody='سلسلة التسليم',
            storage_location='مكان التخزين',
            notes='ملاحظات الدليل',
            case_id=case.id,
            suspect_id=suspect.id
        )
        db.session.add(evidence)
        db.session.commit()
        
        # التحقق من إنشاء الدليل
        self.assertEqual(evidence.evidence_number, 'EVI-2023-0001')
        self.assertEqual(evidence.type, 'physical')
        self.assertEqual(evidence.description, 'دليل اختبار')
        self.assertEqual(evidence.case_id, case.id)
        self.assertEqual(evidence.suspect_id, suspect.id)
        
        # التحقق من العلاقات
        self.assertEqual(evidence.case.case_number, 'CASE-2023-0001')
        self.assertEqual(evidence.suspect.name, 'متهم اختبار')
    
    def test_report_model(self):
        """اختبار نموذج التقرير"""
        # إنشاء قضية
        case = Case(
            case_number='CASE-2023-0001',
            title='قضية اختبار',
            status='open',
            investigator_id=self.user.id
        )
        db.session.add(case)
        db.session.commit()
        
        # إنشاء تقرير
        report = Report(
            case_id=case.id,
            author_id=self.user.id,
            report_type='investigative',
            title='تقرير اختبار',
            content='محتوى التقرير'
        )
        db.session.add(report)
        db.session.commit()
        
        # التحقق من إنشاء التقرير
        self.assertEqual(report.report_type, 'investigative')
        self.assertEqual(report.title, 'تقرير اختبار')
        self.assertEqual(report.content, 'محتوى التقرير')
        self.assertEqual(report.case_id, case.id)
        self.assertEqual(report.author_id, self.user.id)
        
        # التحقق من العلاقات
        self.assertEqual(report.case.case_number, 'CASE-2023-0001')
        self.assertEqual(report.author.username, 'test_user')

if __name__ == '__main__':
    unittest.main()
