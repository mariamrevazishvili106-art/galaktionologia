from flask import Flask, session, redirect, url_for
from flask_admin import Admin
from flask_admin.contrib.sqla import ModelView
from ext import app, db
from models import User, Submit, Quiz, Question

class SecureModelView(ModelView):
    def is_accessible(self):
        user_id = session.get('user_id')
        if user_id:
            user = User.query.get(user_id)
            return user and user.role == "admin"
        return False

    def inaccessible_callback(self, name, **kwargs):
        return redirect(url_for('login'))

admin = Admin(app, name='ᲒᲐᲚᲐᲙᲢᲘᲝᲜᲝᲚᲝᲒᲘᲐ', url='/saidumlo-karibche')

admin.add_view(SecureModelView(User, db.session))
admin.add_view(SecureModelView(Submit, db.session))
admin.add_view(SecureModelView(Quiz, db.session))
admin.add_view(SecureModelView(Question, db.session))

import routes
with app.app_context():
    user = User.query.filter_by(username="lacrane").first()
    if user:
        user.role = "admin"
        db.session.commit()
if __name__ == "__main__":
    app.run(debug=True)



