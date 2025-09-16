from flask import render_template, redirect, url_for, request
from flask_login import UserMixin, login_user, login_required, current_user, logout_user


def apply_user_routes(app, login_manager, users):
    class User(UserMixin):
        pass

    @login_manager.user_loader
    def user_loader(user_id):
        if user_id not in users:
            return None
        user = User()
        user.id = user_id
        return user

    @app.route("/signup", methods=["GET"])
    def get_signup():
        return render_template("signup.html")
    
    @app.route("/signup", methods=["POST"])
    def post_signup():
        email = request.form["email"]
        password = request.form["password"]
        if email in users:
            return "Email already registered <a href='/login'>Login here</a>", 400
        users[email] = {"password": password}
        user = User()
        user.id = email
        login_user(user)
        return redirect(url_for("home"))
    
    @app.route("/login", methods=["GET"])
    def get_login():
        return render_template("login.html")
    
    @app.route("/login", methods=["POST"])
    def post_login():
        email = request.form["email"]
        if email not in users or request.form["password"] != users[email]["password"]:
            return "Invalid credentials <a href='/login'>Try again</a>", 400
        user = User()
        user.id = email
        login_user(user)
        return redirect(url_for("home"))
    
    @app.route("/protected")
    @login_required
    def protected():
        return f"Logged in as: {current_user.id}"
    
    @app.route('/logout')
    def logout():
        logout_user()
        return redirect(url_for('home'))
