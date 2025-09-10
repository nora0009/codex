from flask_wtf import FlaskForm
from wtforms import StringField, TextAreaField, PasswordField, SelectField, DateField, BooleanField, SubmitField
from wtforms.validators import DataRequired, Email, EqualTo, Length, ValidationError
from src.models import User, Case, CaseStatus, CasePriority, Suspect, SuspectStatus, Evidence, EvidenceType, Report, ReportType

class LoginForm(FlaskForm):
    username = StringField('اسم المستخدم', validators=[DataRequired()])
    password = PasswordField('كلمة المرور', validators=[DataRequired()])
    remember_me = BooleanField('تذكرني')
    submit = SubmitField('تسجيل الدخول')

class RegistrationForm(FlaskForm):
    username = StringField('اسم المستخدم', validators=[DataRequired(), Length(min=4, max=20)])
    email = StringField('البريد الإلكتروني', validators=[DataRequired(), Email()])
    full_name = StringField('الاسم الكامل', validators=[DataRequired(), Length(max=120)])
    badge_number = StringField('رقم الشارة', validators=[DataRequired(), Length(max=20)])
    department = StringField('القسم', validators=[DataRequired(), Length(max=64)])
    rank = StringField('الرتبة', validators=[DataRequired(), Length(max=64)])
    password = PasswordField('كلمة المرور', validators=[DataRequired(), Length(min=8)])
    password2 = PasswordField('تأكيد كلمة المرور', validators=[
        DataRequired(), EqualTo('password')])
    submit = SubmitField('إنشاء الحساب')

    def validate_username(self, username):
        user = User.query.filter_by(username=username.data).first()
        if user:
            raise ValidationError('اسم المستخدم مستخدم بالفعل، يرجى اختيار اسم آخر.')

    def validate_email(self, email):
        user = User.query.filter_by(email=email.data).first()
        if user:
            raise ValidationError('البريد الإلكتروني مستخدم بالفعل، يرجى اختيار بريد آخر.')

    def validate_badge_number(self, badge_number):
        user = User.query.filter_by(badge_number=badge_number.data).first()
        if user:
            raise ValidationError('رقم الشارة مستخدم بالفعل، يرجى اختيار رقم آخر.')

class CaseForm(FlaskForm):
    case_number = StringField('رقم القضية', validators=[DataRequired(), Length(max=50)])
    title = StringField('عنوان القضية', validators=[DataRequired(), Length(max=200)])
    description = TextAreaField('وصف القضية', validators=[DataRequired()])
    status = SelectField('الحالة', choices=[(s, s) for s in vars(CaseStatus).values() if isinstance(s, str)])
    priority = SelectField('الأولوية', choices=[(p, p) for p in vars(CasePriority).values() if isinstance(p, str)])
    location = StringField('الموقع', validators=[DataRequired(), Length(max=200)])
    jurisdiction = StringField('الولاية القضائية', validators=[DataRequired(), Length(max=100)])
    department = StringField('القسم', validators=[DataRequired(), Length(max=100)])
    submit = SubmitField('حفظ')

class SuspectForm(FlaskForm):
    name = StringField('الاسم', validators=[DataRequired(), Length(max=100)])
    alias = StringField('الاسم المستعار', validators=[Length(max=100)])
    date_of_birth = DateField('تاريخ الميلاد')
    place_of_birth = StringField('مكان الميلاد', validators=[Length(max=100)])
    nationality = StringField('الجنسية', validators=[Length(max=50)])
    id_number = StringField('رقم الهوية', validators=[Length(max=50)])
    address = StringField('العنوان', validators=[Length(max=200)])
    phone = StringField('الهاتف', validators=[Length(max=20)])
    email = StringField('البريد الإلكتروني', validators=[Email(), Length(max=120)])
    status = SelectField('الحالة', choices=[(s, s) for s in vars(SuspectStatus).values() if isinstance(s, str)])
    notes = TextAreaField('ملاحظات')
    submit = SubmitField('حفظ')

class EvidenceForm(FlaskForm):
    evidence_number = StringField('رقم الدليل', validators=[DataRequired(), Length(max=50)])
    type = SelectField('نوع الدليل', choices=[(t, t) for t in vars(EvidenceType).values() if isinstance(t, str)])
    description = TextAreaField('وصف الدليل', validators=[DataRequired()])
    location_found = StringField('مكان العثور على الدليل', validators=[DataRequired(), Length(max=200)])
    chain_of_custody = TextAreaField('سلسلة التسليم')
    storage_location = StringField('مكان التخزين', validators=[DataRequired(), Length(max=200)])
    notes = TextAreaField('ملاحظات')
    submit = SubmitField('حفظ')

class ReportForm(FlaskForm):
    case_id = SelectField('القضية', coerce=int, validators=[DataRequired()])
    report_type = SelectField('نوع التقرير', choices=[(r, r) for r in vars(ReportType).values() if isinstance(r, str)])
    title = StringField('عنوان التقرير', validators=[DataRequired(), Length(max=200)])
    content = TextAreaField('محتوى التقرير', validators=[DataRequired()])
    submit = SubmitField('حفظ')

    def __init__(self, *args, **kwargs):
        super(ReportForm, self).__init__(*args, **kwargs)
        self.case_id.choices = [(c.id, f'{c.case_number} - {c.title}') for c in Case.query.order_by(Case.case_number).all()]
