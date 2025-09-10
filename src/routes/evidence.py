from flask import render_template, request, redirect, url_for, flash, jsonify
from flask_login import login_required, current_user
from src.models import Evidence, db
from flask import Blueprint

evidence_bp = Blueprint('evidence', __name__)
from src.forms import EvidenceForm

@evidence_bp.route('/')
@login_required
def index():
    page = request.args.get('page', 1, type=int)
    evidence_items = Evidence.query.order_by(Evidence.date_found.desc()).paginate(
        page, per_page=10, error_out=False)
    return render_template('evidence/index.html', evidence=evidence_items)

@evidence_bp.route('/create', methods=['GET', 'POST'])
@login_required
def create():
    form = EvidenceForm()
    if form.validate_on_submit():
        evidence = Evidence(evidence_number=form.evidence_number.data,
                           type=form.type.data,
                           description=form.description.data,
                           location_found=form.location_found.data,
                           chain_of_custody=form.chain_of_custody.data,
                           storage_location=form.storage_location.data,
                           notes=form.notes.data)
        
        db.session.add(evidence)
        db.session.commit()
        
        flash('تم تسجيل الدليل بنجاح!', 'success')
        return redirect(url_for('evidence.details', id=evidence.id))
    
    return render_template('evidence/create.html', form=form)

@evidence_bp.route('/<int:id>')
@login_required
def details(id):
    evidence = Evidence.query.get_or_404(id)
    return render_template('evidence/details.html', evidence=evidence)

@evidence_bp.route('/<int:id>/edit', methods=['GET', 'POST'])
@login_required
def edit(id):
    evidence = Evidence.query.get_or_404(id)
    form = EvidenceForm(obj=evidence)
    
    if form.validate_on_submit():
        evidence.evidence_number = form.evidence_number.data
        evidence.type = form.type.data
        evidence.description = form.description.data
        evidence.location_found = form.location_found.data
        evidence.chain_of_custody = form.chain_of_custody.data
        evidence.storage_location = form.storage_location.data
        evidence.notes = form.notes.data
        
        db.session.commit()
        flash('تم تحديث معلومات الدليل بنجاح!', 'success')
        return redirect(url_for('evidence.details', id=evidence.id))
    
    return render_template('evidence/edit.html', form=form, evidence=evidence)
