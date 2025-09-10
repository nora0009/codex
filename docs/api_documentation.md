# توثيق API

## نظرة عامة

توفر واجهة برمجة التطبيقات (API) نقاط نهاية (endpoints) للوصول إلى موارد النظام برمجياً.

## المصادقة

جمطلبات API تتطلب مصادقة باستخدام JWT (JSON Web Tokens). للحصول على التوكن:

```http
POST /api/auth/login
Content-Type: application/json

{
    "username": "your_username",
    "password": "your_password"
}

سيتم إرجاع التوكن في الرد. يجب تضمين التوكن في رؤوس الطلبات اللاحقة:
Authorization: Bearer your_token

نقطات النهاية
المصادقة
تسجيل الدخول
POST /api/auth/login

المدخلات:
{
    "username": "string",
    "password": "string"
}

الخرج:

{
    "token": "string",
    "user": {
        "id": integer,
        "username": "string",
        "email": "string",
        "full_name": "string",
        "role": "string"
    }
}

تسجيل الخروج
POST /api/auth/logout

القضايا
الحصول على جميع القضايا
GET /api/cases

المدخلات:
{
    "page": integer,
    "per_page": integer,
    "status": string,
    "priority": string,
    "search": string
}

الخرج:
{
    "cases": [
        {
            "id": integer,
            "case_number": "string",
            "title": "string",
            "status": "string",
            "priority": "string",
            "date_opened": "datetime",
            "date_closed": "datetime",
            "location": "string",
            "jurisdiction": "string",
            "department": "string",
            "investigator": {
                "id": integer,
                "full_name": "string"
            }
        }
    ],
    "pagination": {
        "page": integer,
        "pages": integer,
        "per_page": integer,
        "total": integer
    }
}

إنشاء قضية جديدة
POST /api/cases

المدخلات:
{
    "case_number": "string",
    "title": "string",
    "description": "string",
    "status": "string",
    "priority": "string",
    "location": "string",
    "jurisdiction": "string",
    "department": "string"
}

الخرج:

{
    "id": integer,
    "case_number": "string",
    "title": "string",
    "status": "string",
    "priority": "string",
    "date_opened": "datetime",
    "location": "string",
    "jurisdiction": "string",
    "department": "string"
}

الحصول على تفاصيل القضية
GET /api/cases/{id}

{
    "id": integer,
    "case_number": "string",
    "title": "string",
    "description": "string",
    "status": "string",
    "priority": "string",
    "date_opened": "datetime",
    "date_closed": "datetime",
    "location": "string",
    "jurisdiction": "string",
    "department": "string",
    "investigator": {
        "id": integer,
        "full_name": "string"
    },
    "suspects": [...],
    "evidence": [...],
    "reports": [...]
}

تحديث القضية
PUT /api/cases/{id}

المدخلات:

{
    "case_number": "string",
    "title": "string",
    "description": "string",
    "status": "string",
    "priority": "string",
    "location": "string",
    "jurisdiction": "string",
    "department": "string"
}
حذف القضية
DELETE /api/cases/{id}

المتهمون
الحصول على جميع المتهمين
GET /api/suspects

المدخلات:
{
    "page": integer,
    "per_page": integer,
    "status": string,
    "search": string
}

الخرج:
{
    "suspects": [
        {
            "id": integer,
            "name": "string",
            "alias": "string",
            "date_of_birth": "date",
            "place_of_birth": "string",
            "nationality": "string",
            "id_number": "string",
            "address": "string",
            "phone": "string",
            "email": "string",
            "status": "string",
            "notes": "string",
            "case": {
                "id": integer,
                "case_number": "string"
            }
        }
    ],
    "pagination": {
        "page": integer,
        "pages": integer,
        "per_page": integer,
        "total": integer
    }
}

إنشاء ملف متهم
POST /api/suspects

المدخلات:
{
    "name": "string",
    "alias": "string",
    "date_of_birth": "date",
    "place_of_birth": "string",
    "nationality": "string",
    "id_number": "string",
    "address": "string",
    "phone": "string",
    "email": "string",
    "status": "string",
    "notes": "string",
    "case_id": integer
}

الخرج:
{
    "id": integer,
    "name": "string",
    "alias": "string",
    "date_of_birth": "date",
    "place_of_birth": "string",
    "nationality": "string",
    "id_number": "string",
    "address": "string",
    "phone": "string",
    "email": "string",
    "status": "string",
    "notes": "string",
    "case": {
        "id": integer,
        "case_number": "string"
    }
}

الحصول على تفاصيل المتهم
GET /api/suspects/{id}

الخرج:
{
    "id": integer,
    "name": "string",
    "alias": "string",
    "date_of_birth": "date",
    "place_of_birth": "string",
    "nationality": "string",
    "id_number": "string",
    "address": "string",
    "phone": "string",
    "email": "string",
    "status": "string",
    "notes": "string",
    "case": {
        "id": integer,
        "case_number": "string",
        "title": "string"
    },
    "evidence": [...],
    "reports": [...]
}

تحديث ملف المتهم
PUT /api/suspects/{id}

المدخلات:
{
    "name": "string",
    "alias": "string",
    "date_of_birth": "date",
    "place_of_birth": "string",
    "nationality": "string",
    "id_number": "string",
    "address": "string",
    "phone": "string",
    "email": "string",
    "status": "string",
    "notes": "string",
    "case_id": integer
}

حذف ملف المتهم
DELETE /api/suspects/{id}

الأدلة
الحصول على جميع الأدلة
GET /api/evidence

المدخلات:
{
    "page": integer,
    "per_page": integer,
    "type": string,
    "case_id": integer,
    "search": string
}

الخرج:
{
    "evidence": [
        {
            "id": integer,
            "evidence_number": "string",
            "type": "string",
            "description": "string",
            "location_found": "string",
            "date_found": "datetime",
            "chain_of_custody": "string",
            "storage_location": "string",
            "notes": "string",
            "case": {
                "id": integer,
                "case_number": "string"
            },
            "suspect": {
                "id": integer,
                "name": "string"
            }
        }
    ],
    "pagination": {
        "page": integer,
        "pages": integer,
        "per_page": integer,
        "total": integer
    }
}

تسجيل دليل جديد
POST /api/evidence

المدخلات:
{
    "evidence_number": "string",
    "type": "string",
    "description": "string",
    "location_found": "string",
    "date_found": "datetime",
    "chain_of_custody": "string",
    "storage_location": "string",
    "notes": "string",
    "case_id": integer,
    "suspect_id": integer
}

الخرج:
{
    "id": integer,
    "evidence_number": "string",
    "type": "string",
    "description": "string",
    "location_found": "string",
    "date_found": "datetime",
    "chain_of_custody": "string",
    "storage_location": "string",
    "notes": "string",
    "case": {
        "id": integer,
        "case_number": "string"
    },
    "suspect": {
        "id": integer,
        "name": "string"
    }
}

الحصول على تفاصيل الدليل
GET /api/evidence/{id}

الخرج:
{
    "id": integer,
    "evidence_number": "string",
    "type": "string",
    "description": "string",
    "location_found": "string",
    "date_found": "datetime",
    "chain_of_custody": "string",
    "storage_location": "string",
    "notes": "string",
    "case": {
        "id": integer,
        "case_number": "string",
        "title": "string"
    },
    "suspect": {
        "id": integer,
        "name": "string"
    },
    "attachments": [...]
}

تحديث الدليل
PUT /api/evidence/{id}

المدخلات:
{
    "evidence_number": "string",
    "type": "string",
    "description": "string",
    "location_found": "string",
    "date_found": "datetime",
    "chain_of_custody": "string",
    "storage_location": "string",
    "notes": "string",
    "case_id": integer,
    "suspect_id": integer
}

حذف الدليل
DELETE /api/evidence/{id}

التقارير
الحصول على جميع التقارير
GET /api/reports

المدخلات:
{
    "page": integer,
    "per_page": integer,
    "type": string,
    "case_id": integer,
    "search": string
}

الخرج:
{
    "reports": [
        {
            "id": integer,
            "report_type": "string",
            "title": "string",
            "content": "string",
            "date_created": "datetime",
            "last_updated": "datetime",
            "case": {
                "id": integer,
                "case_number": "string"
            },
            "author": {
                "id": integer,
                "full_name": "string"
            }
        }
    ],
    "pagination": {
        "page": integer,
        "pages": integer,
        "per_page": integer,
        "total": integer
    }
}

إنشاء تقرير جديد
POST /api/reports

المدخلات:
{
    "case_id": integer,
    "report_type": "string",
    "title": "string",
    "content": "string"
}

الخرج:
{
    "id": integer,
    "report_type": "string",
    "title": "string",
    "content": "string",
    "date_created": "datetime",
    "last_updated": "datetime",
    "case": {
        "id": integer,
        "case_number": "string"
    },
    "author": {
        "id": integer,
        "full_name": "string"
    }
}

الحصول على تفاصيل التقرير
GET /api/reports/{id}

الخرج:
{
    "id": integer,
    "report_type": "string",
    "title": "string",
    "content": "string",
    "date_created": "datetime",
    "last_updated": "datetime",
    "case": {
        "id": integer,
        "case_number": "string",
        "title": "string"
    },
    "author": {
        "id": integer,
        "full_name": "string"
    },
    "attachments": [...]
}

تحديث التقرير
PUT /api/reports/{id}

المدخلات:
{
    "report_type": "string",
    "title": "string",
    "content": "string"
}

حذف التقرير
DELETE /api/reports/{id}

الأخطاء
تقوم واجهة API بإرجاع رسائل خطأ باستخدام أكواد HTTP القياسية:

200: النجاح
201: تم الإنشاء
400: طلب سيء
401: غير مصرح به
403: ممنوع
404: غير موجود
422: فشل التحقق
500: خطأ داخلي في الخادم
مثال على خطأ:
{
    "error": {
        "code": 400,
        "message": "رسالة الخطأ"
    }
}

الحدود
الحدود المفروضة على الطلبات
الحد الأقصى لحجم الملف: 16MB
الحد الأقصى لعدد النتائج في الصفحة: 100
الحدود المفروضة على البيانات
أقصى طول للنصوص: 5000 حرف
أقصى طول للأرقام: 20 رقم
أقصى طول للتواريخ: 10 أحرف
أمثلة
مثال: البحث عن القضايا
GET /api/cases?status=open&priority=high&search=سرقة&page=1&per_page=10

مثال: إنشاء قضية جديدة
POST /api/cases
Content-Type: application/json
Authorization: Bearer your_token

{
    "case_number": "CASE-2023-0001",
    "title": "قضية سرقة مسلحة",
    "description": "تم سرقة محل تجاري بالقوة",
    "status": "open",
    "priority": "high",
    "location": "شارع الملك فهد، الرياض",
    "jurisdiction": "شرطة الرياض",
    "department": "التحقيق الجنائي"
}

مثال: رفع ملف
POST /api/evidence/1/attachments
Authorization: Bearer your_token
Content-Type: multipart/form-data

file: [file content]

التحديثات
سيتم تحديث هذا التوثيق بانتظام لتعكس أي تغييرات في واجهة API. للحصول على أحدث الإصدارات، راجع المستودع الرسمي.

