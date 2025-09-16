from lib.database_connection import get_flask_database_connection
from flask import render_template, request, redirect

def apply_space_routes(app):
    @app.route('/homepage', methods=['GET'])
    def get_homepage(): 
        return render_template('/homepage.html')
    
    @app.route('/list-a-space', methods=['GET'])
    def get_list_a_space():
        return render_template('/list-a-space.html')
    
    @app.route('/my-spaces', methods=['POST'])
    def get_my_spaces(): 
        return render_template('/my-spaces.html')

    @app.route('/list-a-space', methods=['POST'])
    def post_list_a_space():
        connection = get_flask_database_connection(app)
        repository = SpacesRepository(connection)
        new_space = Space(None, name, description, price_per_night, available_from, available_until)
        repository.create(new_space) 
        return redirect('/my-spaces.html')