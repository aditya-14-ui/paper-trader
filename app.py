import os
from flask import Flask, render_template, request, redirect, url_for, flash
from flask_login import (LoginManager, login_user, logout_user,
                         login_required, current_user)
from models import db, User
from quotes import get_quote, list_symbols

app = Flask(__name__)
app.config["SECRET_KEY"] = os.environ.get("SECRET_KEY", "dev-only-change-me")
app.config["SQLALCHEMY_DATABASE_URI"] = "sqlite:///paper_trader.db"

db.init_app(app)

login_manager = LoginManager(app)
login_manager.login_view = "login"  # where to send people who aren't logged in


@login_manager.user_loader
def load_user(user_id):
    return db.session.get(User, int(user_id))


with app.app_context():
    db.create_all()  # creates the tables if they don't exist yet


@app.route("/")
def home():
    return render_template("home.html")


@app.route("/quote", methods=["GET", "POST"])
def quote():
    result, error = None, None
    if request.method == "POST":
        symbol = request.form.get("symbol", "")
        result = get_quote(symbol)
        if result is None:
            error = f"No data for '{symbol}'."
    return render_template("quote.html", result=result, error=error,
                           symbols=list_symbols())


@app.route("/signup", methods=["GET", "POST"])
def signup():
    if request.method == "POST":
        username = request.form.get("username", "").strip()
        password = request.form.get("password", "")

        if not (3 <= len(username) <= 20):
            flash("Username must be 3 to 20 characters.", "warning")
        elif len(password) < 6:
            flash("Password must be at least 6 characters.", "warning")
        elif User.query.filter_by(username=username).first():
            flash("That username is taken.", "warning")
        else:
            user = User(username=username)
            user.set_password(password)
            db.session.add(user)
            db.session.commit()
            login_user(user)
            return redirect(url_for("dashboard"))
    return render_template("signup.html")


@app.route("/login", methods=["GET", "POST"])
def login():
    if request.method == "POST":
        username = request.form.get("username", "").strip()
        password = request.form.get("password", "")
        user = User.query.filter_by(username=username).first()
        if user and user.check_password(password):
            login_user(user)
            return redirect(url_for("dashboard"))
        flash("Wrong username or password.", "danger")
    return render_template("login.html")


@app.route("/logout")
def logout():
    logout_user()
    return redirect(url_for("home"))


@app.route("/dashboard")
@login_required
def dashboard():
    return render_template("dashboard.html")


if __name__ == "__main__":
    app.run(debug=True)