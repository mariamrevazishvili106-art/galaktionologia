from flask import Flask, render_template
from flask_sqlalchemy import SQLAlchemy

from forms import RegisterForm, LoginForm, SubmitForm

app = Flask(__name__)
app.config["SECRET_KEY"] = "mtvare17"
app.config["SQLALCHEMY_DATABASE_URI"]="sqlite:///database.db"

db = SQLAlchemy(app)