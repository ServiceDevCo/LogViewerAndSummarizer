from flask import render_template, Blueprint, flash, redirect, url_for
from app import db
from app.models import Folder, LogSummary, SmtpConfig, EmailTemplate
from app.forms import FolderForm, SmtpConfigForm, EmailTemplateForm
from datetime import datetime, timedelta

bp = Blueprint('main', __name__)

@bp.context_processor
def inject_globals():
    """
    Injects global variables into all templates.
    - recent_failures: A list of log summaries with failures from the last 24 hours.
    """
    one_day_ago = datetime.utcnow() - timedelta(days=1)
    recent_failures = LogSummary.query.filter(
        LogSummary.failure_count > 0,
        LogSummary.date > one_day_ago
    ).all()
    return dict(recent_failures=recent_failures)

@bp.route('/')
@bp.route('/index')
def index():
    """Dashboard page, showing log summaries and charts."""
    summaries = LogSummary.query.order_by(LogSummary.date.desc()).all()
    return render_template('index.html', title='Home', summaries=summaries)

@bp.route('/folders', methods=['GET', 'POST'])
def folders():
    """Page for configuring folders to monitor."""
    form = FolderForm()
    if form.validate_on_submit():
        folder = Folder(path=form.path.data, frequency=form.frequency.data)
        db.session.add(folder)
        db.session.commit()
        flash('Folder has been configured.')
        return redirect(url_for('main.folders'))
    folders = Folder.query.all()
    return render_template('folders.html', title='Configure Folders', form=form, folders=folders)

@bp.route('/smtp', methods=['GET', 'POST'])
def smtp_config():
    """Page for configuring SMTP settings."""
    config = SmtpConfig.query.first()
    form = SmtpConfigForm(obj=config)
    if form.validate_on_submit():
        if not config:
            config = SmtpConfig()
        form.populate_obj(config)
        db.session.add(config)
        db.session.commit()
        flash('SMTP configuration has been saved.')
        return redirect(url_for('main.smtp_config'))
    return render_template('smtp.html', title='SMTP Configuration', form=form)

@bp.route('/templates')
def email_templates():
    """Page for listing and managing email templates."""
    templates = EmailTemplate.query.all()
    return render_template('email_templates.html', title='Email Templates', templates=templates)

@bp.route('/template/new', methods=['GET', 'POST'])
def new_email_template():
    """Page for creating a new email template."""
    form = EmailTemplateForm()
    if form.validate_on_submit():
        template = EmailTemplate(name=form.name.data, subject=form.subject.data, body=form.body.data)
        db.session.add(template)
        db.session.commit()
        flash('Email template has been created.')
        return redirect(url_for('main.email_templates'))
    return render_template('email_template_form.html', title='New Email Template', form=form)

@bp.route('/template/<int:id>', methods=['GET', 'POST'])
def edit_email_template(id):
    """Page for editing an existing email template."""
    template = EmailTemplate.query.get_or_404(id)
    form = EmailTemplateForm(obj=template)
    if form.validate_on_submit():
        form.populate_obj(template)
        db.session.commit()
        flash('Email template has been updated.')
        return redirect(url_for('main.email_templates'))
    return render_template('email_template_form.html', title='Edit Email Template', form=form)

@bp.route('/template/<int:id>/delete', methods=['POST'])
def delete_email_template(id):
    """Route to delete an email template."""
    template = EmailTemplate.query.get_or_404(id)
    db.session.delete(template)
    db.session.commit()
    flash('Email template has been deleted.')
    return redirect(url_for('main.email_templates'))
