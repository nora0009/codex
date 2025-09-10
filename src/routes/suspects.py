from flask import render_template, request, redirect, url_for, flash, jsonify
from flask_login import login_required, current_user
from src.models import Suspect, db
from flask import Blueprint

suspects_bp = Blueprint('suspects', __name__)
from src.forms import SuspectForm

@suspects_bp.route('/')
@login_required
def index():
    page = request.args.get('page', 1, type=int)
    suspects = Suspect.query.order_by(Suspect.name).paginate(
        page, per_page=10, error_out=False)
    return render_template('suspects/index.html', suspects=suspects)

@suspects_bp.route('/create', methods=['GET', 'POST'])
@login_required
def create():
    form = SuspectForm()
    if form.validate_on_submit():
        suspect = Suspect(name=form.name.data,
                         alias=form.alias.data,
                         date_of_birth=form.date_of_birth.data,
                         place_of_birth=form.place_of_birth.data,
                         nationality=form.nationality.data,
                         id_number=form.id_number.data,
                         address=form.address.data,
                         phone=form.phone.data,
                         email=form.email.data,
                         status=form.status.data,
                         notes=form.notes.data)
        
        db.session.add(suspect)
        db.session.commit()
        
        flash('تم إنشاء ملف المتهم بنجاح!', 'success')
        return redirect(url_for('suspects.details', id=suspect.id))
    
    return render_template('suspects/create.html', form=form)

@suspects_bp.route('/<int:id>')
@login_required
def details(id):
    suspect = Suspect.query.get_or_404(id)
    return render_template('suspects/details.html', suspect=suspect)

@suspects_bp.route('/<int:id>/edit', methods=['GET', 'POST'])
@login_required
def edit(id):
    suspect = Suspect.query.get_or_404(id)
    form = SuspectForm(obj=suspect)
    
    if form.validate_on_submit():
        suspect.name = form.name.data
        suspect.alias = form.alias.data
        suspect.date_of_birth = form.date_of_birth.data
        suspect.place_of_birth = form.place_of_birth.data
        suspect.nationality = form.nationality.data
        suspect.id_number = form.id_number.data
        suspect.address = form.address.data
        suspect.phone = form.phone.data
        suspect.email = form.email.data
        suspect.status = form.status.data
        suspect.notes = form.notes.data
        
        db.session.commit()
        flash('تم تحديث ملف المتهم بنجاح!', 'success')
        return redirect(url_for('suspects.details', id=suspect.id))
    
    return render_template('suspects/edit.html', form=form, suspect=suspect)
