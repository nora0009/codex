# دليل التثبيت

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

التكوين
قاعدة البيانات
التطبيق يدعم قواعد البيانات التالية:

SQLite (الافتراضي)
PostgreSQL
MySQL
لإعداد قاعدة بيانات مختلفة، قم بتعديل متغير DATABASE_URL في ملف .env.

البريد الإلكتروني
لتفعيل إرسال البريد الإلكتروني، قم بإعداد متغيرات البيئة التالية:

MAIL_SERVER
MAIL_PORT
MAIL_USE_TLS
MAIL_USERNAME
MAIL_PASSWORD
MAIL_DEFAULT_SENDER
الصور والمرفقات
لإعداد مجلد التحميلات، قم بتعديل متغير UPLOAD_FOLDER في ملف config.py.

مشاكل شائعة
مشاكل التثبيت

إذا واجهت مشاكل في تثبيت التبعيات، جرب تحديث pip:
pip install --upgrade pip

مشاكل قاعدة البيانات
إذا واجهت مشاكل في قاعدة البيانات، جرب إعادة تطبيق الترحيلات:
flask db downgrade
flask db upgrade

مشاكل الصور
تأكد من وجود مجلد التحميلات وأنه قابل للكتابة.

المساعدة
إذا واجهت أي مشاكل، يمكنك:

فشاء تذكرة في مستودع GitHub
التواصل مع فريق الدعم