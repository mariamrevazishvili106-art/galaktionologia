from ext import app, db
from models import User, Submit, Quiz, Question
with app.app_context():
    db.create_all()
exit()