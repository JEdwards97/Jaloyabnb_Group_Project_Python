from lib.database_connection import get_flask_database_connection
from flask import render_template

def apply_user_routes(app):
    
    @app.route('/signup', methods=['POST'])
    def signup():
        return render_template("signup.html")