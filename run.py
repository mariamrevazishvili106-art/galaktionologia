from ext import app, db
from flask_admin import Admin
from flask_admin.contrib.sqla import ModelView
from models import User, Submit, Quiz, Question
from flask import session, redirect, url_for
import routes

admin = Admin(app, name='ᲒᲐᲚᲐᲙᲢᲘᲝᲜᲝᲚᲝᲒᲘᲐ', url='/saidumlo-karibche')

class SecureModelView(ModelView):
    def is_accessible(self):
        user_id = session.get('user_id')
        if user_id:
            user = db.session.get(User, user_id)
            return user and user.role == "admin"
        return False

    def inaccessible_callback(self, name, **kwargs):
        return redirect(url_for('login'))

admin.add_view(SecureModelView(User, db.session))
admin.add_view(SecureModelView(Submit, db.session))
admin.add_view(SecureModelView(Quiz, db.session))
admin.add_view(SecureModelView(Question, db.session))

if __name__ == "__main__":
    app.run(host="0.0.0.0")