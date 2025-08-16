from flask_wtf import FlaskForm
from wtforms import StringField, IntegerField, SubmitField, PasswordField, BooleanField, TextAreaField
from wtforms.validators import DataRequired, Email

class FolderForm(FlaskForm):
    path = StringField('Folder Path', validators=[DataRequired()])
    frequency = IntegerField('Monitoring Frequency (minutes)', default=60, validators=[DataRequired()])
    submit = SubmitField('Save')

class SmtpConfigForm(FlaskForm):
    server = StringField('SMTP Server', validators=[DataRequired()])
    port = IntegerField('Port', validators=[DataRequired()])
    use_tls = BooleanField('Use TLS')
    username = StringField('Username')
    password = PasswordField('Password')
    sender_email = StringField('Sender Email', validators=[DataRequired(), Email()])
    recipient_email = StringField('Recipient Email for Notifications', validators=[DataRequired(), Email()])
    submit = SubmitField('Save Configuration')

class EmailTemplateForm(FlaskForm):
    name = StringField('Template Name', validators=[DataRequired()])
    subject = StringField('Subject', validators=[DataRequired()])
    body = TextAreaField('Body', validators=[DataRequired()])
    submit = SubmitField('Save Template')
