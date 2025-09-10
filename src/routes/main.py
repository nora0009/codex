from flask import Blueprint, render_template, request, redirect, url_for, flash, jsonify
from flask_login import login_required, current_user
from src.models import Case, Suspect, Evidence, Report, db

# تعريف Blueprint الخاص بالمسارات الرئيسية
main_bp = Blueprint('main', __name__)

@main_bp.route('/')
def index():
    if current_user.is_authenticated:
        return redirect(url_for('main.dashboard'))
    return redirect(url_for('auth.login'))

@main_bp.route('/dashboard')
@login_required
def dashboard():
    # إحصائيات عامة
    total_cases = Case.query.count()
    open_cases = Case.query.filter_by(status='open').count()
    closed_cases = Case.query.filter_by(status='closed').count()
    total_suspects = Suspect.query.count()
    total_evidence = Evidence.query.count()
    total_reports = Report.query.count()
    
    # القضايا الأخيرة
    recent_cases = Case.query.order_by(Case.date_opened.desc()).limit(5).all()
    
    # المجرمين المطلوبين
    wanted_suspects = Suspect.query.filter_by(status='in_custody').all()
    
    return render_template('main/dashboard.html', 
                          total_cases=total_cases,
                          open_cases=open_cases,
                          closed_cases=closed_cases,
                          total_suspects=total_suspects,
                          total_evidence=total_evidence,
                          total_reports=total_reports,
                          recent_cases=recent_cases,
                          wanted_suspects=wanted_suspects)

@main_bp.route('/stats')
@login_required
def get_wanted_stats():
    try:
        # استعلام للحصول على إحصائيات المجرمين المطلوبين
        stats = db.session.query(
            Suspect.status,
            db.func.count(Suspect.id).label('count')
        ).group_by(Suspect.status).all()
        
        # تحويل النتائج إلى قاموس
        stats_dict = {status: count for status, count in stats}
        
        return jsonify(stats_dict)
    except Exception as e:
        return jsonify({'error': str(e)}), 500
