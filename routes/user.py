from flask import render_template, redirect, url_for, request, flash
from flask_login import UserMixin, login_user, login_required, current_user, logout_user
from lib.database_connection import get_flask_database_connection
from lib.user_repository import UserRepository
from lib.user import User as UserModel, ValidationError
from datetime import datetime

def apply_user_routes(app, login_manager):
    class User(UserMixin):
        def __init__(self, user_model):
            self.id = str(user_model.id)
            self.user_model = user_model

        @property
        def name(self):
            return self.user_model.name
        
    @login_manager.user_loader
    def user_loader(user_id):
        connection = get_flask_database_connection(app)
        repository = UserRepository(connection)
        user_model = repository.find(user_id)
        if user_model is None:
            return None
        return User(user_model)

    @app.route("/signup", methods=["GET","POST"])
    def signup():
        if current_user.is_authenticated:
            return redirect(url_for("home"))  # already logged in → go home
        if request.method == 'POST':
            connection = get_flask_database_connection(app)
            repository = UserRepository(connection)
            
            email = request.form["email"]
            password = request.form["password"]
            name = request.form["name"]
            dob_str = request.form["dob"] 
            phone = request.form["phone"]
            
            if not dob_str:
                flash("Date of birth is required.", "error")
                return render_template("signup.html")
            
            for user in repository.all():
                print(user)
                if email == user.email:
                    flash("Email already registered", "error")
                    return render_template("signup.html")
            
            try:
                dob = datetime.strptime(dob_str, "%Y-%m-%d").date()
            except ValueError:
                flash("Invalid date format. Please use YYYY-MM-DD.", "error")
                return render_template("signup.html")

            try:
                new_user = UserModel.create(None, name, email, dob, phone, password)
            except ValidationError as e:
                flash(str(e), "error")
                return render_template("signup.html")

            
            repository.create(new_user)
            
            user = User(new_user)
            login_user(user)
            
            return redirect(url_for("home"))
        return render_template("signup.html")
    
    @app.route("/login", methods=["GET","POST"])
    def post_login():
        if request.method == 'POST':
            connection = get_flask_database_connection(app)
            repository = UserRepository(connection)
            
            email = request.form["email"]
            password = request.form["password"]
            
            existing_user = repository.find_by_email(email)
            if existing_user is None:
                flash("User does not exist", "error")
                return render_template("login.html")
            
            if not existing_user.check_password(password):
                flash("Invalid credentials", "error")
                return render_template("login.html")
            
            user = User(existing_user)
            login_user(user)
            
            return redirect(url_for("home"))
        return render_template("login.html")
        
    
    @app.route("/protected")
    @login_required
    def protected():
        return f"Logged in as: {current_user.id}"
    
    @app.route('/logout')
    def logout():
        logout_user()
        return redirect(url_for('home'))
