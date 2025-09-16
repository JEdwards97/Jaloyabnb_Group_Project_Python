import os
from flask import Flask, request, render_template
from flask_login import current_user
from flask_login import current_user
import flask_login

app = Flask(__name__)


from routes.space import apply_space_routes
apply_space_routes(app)

# These lines start the server if you run this file directly
# They also start the server configured to use the test database
# if started in test mode.
app.secret_key = os.urandom(24)

login_manager = flask_login.LoginManager()
login_manager.init_app(app)

@app.route('/')
def home():
    print(users)
    return render_template('home.html', user=current_user if current_user.is_authenticated else None)

@app.errorhandler(404)
def page_not_found(e):
    return render_template('404.html'), 404

from routes.user import apply_user_routes

users = {}

apply_user_routes(app, login_manager, users)

if __name__ == '__main__':
    app.run(debug=True, port=int(os.environ.get('PORT', 5001)))


