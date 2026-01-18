from flask_wtf import FlaskForm
from wtforms import StringField, PasswordField, SelectField, TextAreaField, FileField, SubmitField
from wtforms.validators import DataRequired, equal_to

class LoginForm(FlaskForm):
    username = StringField("შეიყვანეთ სახელი", validators=[DataRequired()])
    password = PasswordField("შეიყვანეთ პაროლი", validators=[DataRequired()])

class RegisterForm(FlaskForm):
    username = StringField("შეიყვანეთ სახელი", validators=[DataRequired()])
    password = PasswordField("შეიყვანეთ პაროლი", validators=[DataRequired()])
    confirm_password = PasswordField("გაიმეორეთ პაროლი",validators=[DataRequired(),
                               equal_to("password", message="საიდუმლო გასაღებები ერთმანეთს უნდა ემთხვეოდეს")])


class SubmitForm(FlaskForm):
    submit_text = TextAreaField(
        label="""აქ შეგიძლიათ ატვირთოთ თქვენი საყვარელი 
გალაკტიონ ტაბიძის ლექსი ან თქვენი საკუთარი ლექსი, 
რომლის დაწერაც გალაკტიონის შემოქმედებამ შთაგაგონათ. 
წერეთ, თუ როგორ იმოქმედა გალაკტიონის სიტყვებმა თქვენზე, 
რა მნიშვნელობა აქვს მას თქვენს ცხოვრებაში და როგორ გახდით მისი თაყვანისმცემელი. 
თქვენ შეგიძლიათ დაამატოთ თქვენი სათქმელი ემოციებზე, შთაბეჭდილებებზე 
და იმ ღირებულებებზე, რომლებსაც გალაკტიონის ლექსებიდან შეიძინეთ.""",
        validators=[DataRequired()],
        render_kw={
            "rows": 10,
            "style": "white-space: pre-wrap; height: 200px; overflow-y: auto;"
        }
    )

    file_upload = FileField(label="თუ გსურთ ფაილის ატვირთვა:")
    submit = SubmitField("გაგზავნა")

