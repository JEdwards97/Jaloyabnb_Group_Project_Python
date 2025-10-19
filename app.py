import os
from flask import Flask, request, render_template
from flask_login import current_user
from flask_login import current_user
import flask_login
from lib.database_connection import get_flask_database_connection
from lib.space_repository import SpaceRepository

app = Flask(__name__)
app.secret_key = os.urandom(24)
login_manager = flask_login.LoginManager()
login_manager.init_app(app)
login_manager.login_view = 'post_login'

@app.route('/')
def home():
    connection = get_flask_database_connection(app)
    repository = SpaceRepository(connection)
    spaces = repository.all()
    return render_template('home.html', spaces=spaces, user=current_user if current_user.is_authenticated else None)

@app.route("/seed")
def seed_database():
    connection = get_flask_database_connection(app)
    connection.connect()
    connection.seed("seeds/jaloya_seed_demo.sql")
    return "Database seeded!"

@app.route('/search', methods=['GET'])
def search_spaces(): 
    connection = get_flask_database_connection(app)
    space_repo = SpaceRepository(connection)    
    location = request.args.get('location')
    searched_spaces = []
    if location:
        searched_spaces = space_repo.find_by_location(location)
    return render_template('search.html', searched_spaces = searched_spaces)

@app.errorhandler(404)
def page_not_found(e):
    return render_template('404.html', user=current_user if current_user.is_authenticated else None), 404

from routes.user import apply_user_routes
apply_user_routes(app, login_manager)

from routes.space import apply_space_routes
apply_space_routes(app)

from routes.booking import apply_booking_routes
apply_booking_routes(app)

if __name__ == '__main__':
    # app.run(debug=True, port=int(os.environ.get('PORT', 5001)))
    port = int(os.environ.get("PORT", 10000))  # Render sets PORT automatically
    app.run(host="0.0.0.0", port=port)

