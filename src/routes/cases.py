from flask import render_template, request, redirect, url_for, flash, jsonify
from flask_login import login_required, current_user
from src.models import Case, db
from flask import Blueprint

cases_bp = Blueprint('cases', __name__)
from src.forms import CaseForm

@cases_bp.route('/')
@login_required
def index():
    page = request.args.get('page', 1, type=int)
    cases = Case.query.order_by(Case.date_opened.desc()).paginate(
        page, per_page=10, error_out=False)
    return render_template('cases/index.html', cases=cases)

@cases_bp.route('/create', methods=['GET', 'POST'])
@login_required
def create():
    form = CaseForm()
    if form.validate_on_submit():
        case = Case(case_number=form.case_number.data,
                    title=form.title.data,
                    description=form.description.data,
                    priority=form.priority.data,
                    location=form.location.data,
                    jurisdiction=form.jurisdiction.data,
                    department=form.department.data)
        
        db.session.add(case)
        db.session.commit()
        
        flash('تم إنشاء القضية بنجاح!', 'success')
        return redirect(url_for('cases.details', id=case.id))
    
    return render_template('cases/create.html', form=form)

@cases_bp.route('/<int:id>')
@login_required
def details(id):
    case = Case.query.get_or_404(id)
    return render_template('cases/details.html', case=case)

@cases_bp.route('/<int:id>/edit', methods=['GET', 'POST'])
@login_required
def edit(id):
    case = Case.query.get_or_404(id)
    form = CaseForm(obj=case)
    
    if form.validate_on_submit():
        case.case_number = form.case_number.data
        case.title = form.title.data
        case.description = form.description.data
        case.priority = form.priority.data
        case.location = form.location.data
        case.jurisdiction = form.jurisdiction.data
        case.department = form.department.data
        case.status = form.status.data
        
        db.session.commit()
        flash('تم تحديث القضية بنجاح!', 'success')
        return redirect(url_for('cases.details', id=case.id))
    
    return render_template('cases/edit.html', form=form, case=case)
