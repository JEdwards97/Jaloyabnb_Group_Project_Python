from lib.database_connection import get_flask_database_connection
from flask import render_template

def apply_space_routes(app):
    @app.route('/list-a-space', methods=['POST'])
    def list_a_space():
        return render_template("list_a_space.html")