from flask_wtf import FlaskForm
from wtforms import StringField,SubmitField
from wtforms.validators import DataRequired

class DataFrom(FlaskForm):
    text=StringField("Enter data", validators=[DataRequired()])
    submit=SubmitField("submit")