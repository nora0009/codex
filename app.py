from src.models import db, login_manager
from flask import Flask, render_template
from datetime import datetime
from flask import Flask
from flask_login import LoginManager
from flask_migrate import Migrate
from flask_mail import Mail
from config import Config

# تهيئة التطبيق

app = Flask(__name__, template_folder='src/templates')

# تمرير الوقت الحالي لجميع القوالب
@app.context_processor
def inject_now():
    return {'now': datetime.now()}
app.config.from_object(Config)

# تهيئة قاعدة البيانات
db.init_app(app)

# تهيئة إدارة الجلسات
login_manager = LoginManager()
login_manager.init_app(app)
login_manager.login_view = 'auth.login'
login_manager.login_message = 'الرجاء تسجيل الدخول للوصول إلى هذه الصفحة'

# تهيئة الترحيل
migrate = Migrate(app, db)

# تهيئة البريد الإلكتروني
mail = Mail(app)

# استيراد النماذج
from src.models import User, Case, Suspect, Evidence, Report, SystemSettings

# استيراد المسارات
# استيراد المسارات بعد تهيئة التطبيق
from src.routes.main import main_bp
from src.routes.auth import auth_bp
from src.routes.cases import cases_bp
from src.routes.suspects import suspects_bp
from src.routes.evidence import evidence_bp
from src.routes.reports import reports_bp
# تسجيل المسارات
app.register_blueprint(main_bp)
app.register_blueprint(auth_bp, url_prefix='/auth')
app.register_blueprint(cases_bp, url_prefix='/cases')
app.register_blueprint(suspects_bp, url_prefix='/suspects')
app.register_blueprint(evidence_bp, url_prefix='/evidence')
app.register_blueprint(reports_bp, url_prefix='/reports')


# دالة لتحميل المستخدم
@login_manager.user_loader
def load_user(user_id):
    return User.query.get(int(user_id))

# دالة للتعامل مع الأخطاء غير المعالجة
@app.errorhandler(404)
def not_found_error(error):
    return render_template('errors/404.html'), 404

@app.errorhandler(500)
def internal_error(error):
    db.session.rollback()
    return render_template('errors/500.html'), 500


# أمر إنشاء مسؤول جديد عبر CLI
import click
from flask.cli import with_appcontext

@app.cli.command('create-admin')
@click.argument('username')
@click.argument('password')
@with_appcontext
def create_admin(username, password):
    user = User(username=username)
    user.set_password(password)
    user.is_admin = True
    db.session.add(user)
    db.session.commit()
    print(f"Admin user '{username}' created successfully.")

# نقطة الدخول للتطبيق
if __name__ == '__main__':
    app.run(debug=True)
