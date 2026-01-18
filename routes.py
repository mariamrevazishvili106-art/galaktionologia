from flask import Flask, render_template, request, redirect, url_for, session, flash
from ext import app, db
from forms import RegisterForm, LoginForm, SubmitForm
from models import User, Submit, Quiz, Question

@app.route("/")
def home():
    # 1. Look for the logged-in user
    user = None
    if "user_id" in session:
        user = User.query.get(session["user_id"])

    # 2. Get all submissions from the database
    all_submits = Submit.query.all()

    # 3. Send both to your index.html
    return render_template("index.html", user=user, submissions=all_submits)


@app.route("/login", methods=["GET", "POST"])
def login():
    form = LoginForm()

    if form.validate_on_submit():
        user = User.query.filter_by(username=form.username.data).first()

        if user and user.password == form.password.data:
            session['user_id'] = user.id
            session['username'] = user.username

            return redirect(url_for('home'))
        else:
            form.username.errors.append("სახელი ან გასაღები მცდარია")
    return render_template("login.html", form=form)

@app.route("/logout")
def logout():
    session.clear()
    return redirect(url_for("home"))


@app.route("/register", methods=["GET", "POST"])
def register():
    form = RegisterForm()
    if form.validate_on_submit():
        username = request.form.get('username')
        user_exists = User.query.filter_by(username=username).first()

        if user_exists:
            flash('IT ALREADY EXISTS', 'danger')
            return redirect('/register')
        new_user = User(
            username=form.username.data,
            password=form.password.data
        )
        db.session.add(new_user)
        db.session.commit()
        return redirect(url_for("login"))

    return (render_template("register.html", form=form))


@ app.route("/profile/")
@ app.route("/profile/<username>")
def profile(username=None):
    if username is None:
        username = session.get('username')
    if not username:
        return redirect(url_for('login'))
    user = User.query.filter_by(username=username).first()
    if user:
        return render_template("profile.html", user=user)
    return "მომხმარებელი ვერ მოიძებნა", 404

@app.route("/submit", methods=["GET", "POST"])
def submit():
    form = SubmitForm()
    if form.validate_on_submit():
        submit_obj = Submit(
            text=form.submit_text.data
        )
        db.session.add(submit_obj)
        db.session.commit()
        return redirect(url_for("home"))
    return render_template("submit.html", form=form)

@app.route("/bio")
def bio():
    return render_template("eqo.html")

@app.route("/quizzes")
def quizzes():
    all_quizzes = Quiz.query.all()
    return render_template("quizzes.html", quizzes=all_quizzes)


@app.route("/create-quiz", methods=["GET", "POST"])
def create_quiz():
    if request.method == "POST":
        new_quiz = Quiz(title=request.form.get("quiz_title"))
        db.session.add(new_quiz)
        db.session.commit()

        new_q = Question(
            text=request.form.get("q_text"),
            option1=request.form.get("opt1"),
            option2=request.form.get("opt2"),
            option3=request.form.get("opt3"),
            option4=request.form.get("opt4"),
            correct_option=int(request.form.get("correct_idx")),
            quiz_id=new_quiz.id
        )
        db.session.add(new_q)
        db.session.commit()
        return redirect(url_for("quizzes"))
    return render_template("create_quiz.html")
@app.route("/quizzes/<int:quiz_id>")
def quiz_detail(quiz_id):
    quiz = Quiz.query.get_or_404(quiz_id)
    return render_template("quiz_view.html", quiz=quiz)

@app.route("/about")
def about():
    return render_template("about.html")

if __name__ == "__main__":
    app.run(debug=True)
