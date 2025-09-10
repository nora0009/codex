from flask import render_template, request, redirect, url_for, flash, jsonify
from flask_login import login_required, current_user
from src.models import Report, db
from flask import Blueprint

reports_bp = Blueprint('reports', __name__)
from src.forms import ReportForm

@reports_bp.route('/')
@login_required
def index():
    page = request.args.get('page', 1, type=int)
    reports = Report.query.order_by(Report.date_created.desc()).paginate(
        page, per_page=10, error_out=False)
    return render_template('reports/index.html', reports=reports)

@reports_bp.route('/create', methods=['GET', 'POST'])
@login_required
def create():
    form = ReportForm()
    if form.validate_on_submit():
        report = Report(case_id=form.case_id.data,
                       author_id=current_user.id,
                       report_type=form.report_type.data,
                       title=form.title.data,
                       content=form.content.data)
        
        db.session.add(report)
        db.session.commit()
        
        flash('تم إنشاء التقرير بنجاح!', 'success')
        return redirect(url_for('reports.details', id=report.id))
    
    return render_template('reports/create.html', form=form)

@reports_bp.route('/<int:id>')
@login_required
def details(id):
    report = Report.query.get_or_404(id)
    return render_template('reports/details.html', report=report)

@reports_bp.route('/<int:id>/edit', methods=['GET', 'POST'])
@login_required
def edit(id):
    report = Report.query.get_or_404(id)
    form = ReportForm(obj=report)
    
    if form.validate_on_submit():
        report.report_type = form.report_type.data
        report.title = form.title.data
        report.content = form.content.data
        
        db.session.commit()
        flash('تم تحديث التقرير بنجاح!', 'success')
        return redirect(url_for('reports.details', id=report.id))
    
    return render_template('reports/edit.html', form=form, report=report)
