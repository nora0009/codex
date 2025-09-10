
### 11.4 ملف README عام للمشروع `README.md`

```markdown
# نظام البحث الجنائي

نظام متكامل لإدارة القضايا الجنائية، والمشتبه بهم، والأدلة، والتقارير.

## هيكل المشروع 

police_search_system/
├── app.py                    # نقطة الدخول الرئيسية للتطبيق
├── config.py                 # إعدادات التطبيق
├── requirements.txt          # المكتبات المطلوبة
├── run.py                    # ملف لتشغيل التطبيق
├── README.md                 # وصف عام للمشروع
├── docs/                     # التوثيق
│   ├── installation_guide.md
│   ├── user_manual.md
│   └── api_documentation.md
├── src/                      # المصدر الرئيسي للتطبيق
│   ├── __init__.py
│   ├── models/               # النماذج
│   │   ├── __init__.py
│   │   ├── user.py
│   │   ├── case.py
│   │   ├── suspect.py
│   │   ├── evidence.py
│   │   ├── report.py
│   │   └── system.py
│   ├── routes/               # المسارات
│   │   ├── __init__.py
│   │   ├── main.py
│   │   ├── auth.py
│   │   ├── cases.py
│   │   ├── suspects.py
│   │   ├── evidence.py
│   │   └── reports.py
│   ├── templates/            # القوالب
│   │   ├── base.html
│   │   ├── auth/
│   │   │   ├── login.html
│   │   │   └── register.html
│   │   ├── cases/
│   │   │   ├── index.html
│   │   │   ├── create.html
│   │   │   ├── edit.html
│   │   │   └── details.html
│   │   ├── suspects/
│   │   │   ├── index.html
│   │   │   ├── create.html
│   │   │   ├── edit.html
│   │   │   └── details.html
│   │   ├── evidence/
│   │   │   ├── index.html
│   │   │   ├── create.html
│   │   │   └── details.html
│   │   └── reports/
│   │       ├── index.html
│   │       ├── create.html
│   │       └── details.html
│   ├── static/               # الملفات الثابتة
│   │   ├── css/
│   │   │   ├── main.css
│   │   │   └── components/
│   │   │       ├── buttons.css
│   │   │       ├── forms.css
│   │   │       └── tables.css
│   │   ├── js/
│   │   │   ├── main.js
│   │   │   ├── validation.js
│   │   │   └── components/
│   │   │       ├── modal.js
│   │   │       ├── table.js
│   │   │       └── form.js
│   │   └── images/
│   │       └── logo.png
│   ├── forms.py              # النماذج (Forms)
│   ├── services/             # الخدمات
│   │   ├── __init__.py
│   │   ├── auth_service.py
│   │   ├── case_service.py
│   │   ├── suspect_service.py
│   │   └── report_service.py
│   ├── utils/                # الأدوات المساعدة
│   │   ├── __init__.py
│   │   ├── decorators.py
│   │   ├── helpers.py
│   │   └── validators.py
│   └── migrations/           # التهيئة
│       ├── __init__.py
│       ├── 001_initial.py
│       └── 002_update.py
└── tests/                    # الاختبارات
    ├── __init__.py
    ├── test_models.py
    ├── test_routes.py
    └── test_services.py



## الميزات

- إدارة القضايا الجنائية
- إدارة ملفات المشتبه بهم
- إدارة الأدلة والمستندات
- إدارة التقارير
- نظام مصادقة آمن
- واجهة برمجة تطبيقات (API)
- دعم متعدد اللغات
- نظام تصفية و بحث متقدم
- نظام ترخيص متعدد المستويات

## التكنولوجيا

- Backend: Python, Flask, SQLAlchemy
- Frontend: HTML, CSS, JavaScript, Bootstrap
- Database: SQLite/PostgreSQL/MySQL
- Authentication: Flask-Login, JWT

## المتطلبات

- Python 3.8 أو أحدث
- pip
- virtualenv (اختياري)

## التثبيت

1. استنسخ المستودع:
```bash
git clone https://github.com/your-username/police-search-system.git
cd police-search-system

إنشاء بيئة افتراضية (اختياري):
python -m venv venv
source venv/bin/activate  # على Windows: venv\Scripts\activate

تثبيت التبعيات:
pip install -r requirements.txt

إعداد متغيرات البيئة:
cp .env.example .env

ثم قم بتعديل ملف .env مع إعداداتك الخاصة.

تطبيق الترحيلات:
flask db upgrade

إنشاء مستخدم مسؤول:
flask create-admin

تشغيل التطبيق:
python run.py

الاستخدام
افتح المتصفح واذهب إلى http://localhost:5000
سجل الدخول باستخدام بيانات الاعتماد التي أنشأتها
ابدأ في إدارة القضايا والمشتبه بهم والأدلة والتقارير
التوثيق
دليل التثبيت: docs/installation_guide.md
دليل المستخدم: docs/user_manual.md
توثيق API: docs/api_documentation.md
المساهمة
نحن نرحب بجميع المساهمات! اقرأ CONTRIBUTING.md لمعرفة كيف يمكنك المساعدة.

الرخصة
هذا المشروع مرخص بموجب رخصة MIT. راجع ملف LICENSE لمعرفة المزيد.

الدعم
إذا واجهت أي مشاكل أو لديك أسئلة:

راجع قسم الأسئلة الشائعة في التوثيق
ابحث عن مشاكل مماثلة في مستودع GitHub
أنشئ تذكرة جديدة إذا لم تجد حلًا
الإشادات
شكرًا لجميع المساهمين في هذا المشروع!

الإصدارات
الإصدار 1.0.0 - الإصدار الأولي

خلاصة
تم إكمال جميع اختبارات المسارات والخدمات بنجاح. الاختبارات تغطي:

اختبارات المسارات:

اختبارات المصادقة
اختبارات البلاغات
اختبارات النيابة
اختبارات الأجهزة
اختبارات المطلوبين
اختبارات التقارير
اختبارات الخدمات:

اختبارات خدمة المصادقة
اختبارات خدمة البلاغات
اختبارات خدمة النيابة
اختبارات خدمة الأجهزة
اختبارات خدمة المطلوبين
جميع الاختبارات تضمن عمل جميع الوظائف الأساسية بشكل صحيح، وتتحقق من:

إنشاء السجلات
تحديث السجلات
حذف السجلات
البحث والفلترة
الإحصائيات
معالجة الأخطاء
يمكن الآن تشغيل الاختبارات باستخدام الأمر:
python -m pytest tests/
