from lib.database_connection import get_flask_database_connection
from flask import render_template, request, redirect, url_for, flash, url_for
from lib.space_repository import SpaceRepository
from lib.user_repository import UserRepository
from lib.space import Space
from lib.booking_repository import *
from lib.user_repository import UserRepository
from flask_login import login_required, current_user
from datetime import date, datetime
from decimal import Decimal

def apply_space_routes(app):    
    @app.route('/list-a-space', methods=['GET', 'POST'])
    @login_required
    def list_a_space():
        user_id = current_user.id
        connection = get_flask_database_connection(app)
        repository = SpaceRepository(connection)
        if request.method == 'POST':
            name = request.form.get('name')
            description = request.form.get('description')
            price_per_night = request.form.get('price_per_night')
            available_from = request.form.get('available_from')
            available_until = request.form.get('available_until')
            available_from_date = datetime.strptime(available_from, "%Y-%m-%d").date()
            available_until_date = datetime.strptime(available_until, "%Y-%m-%d").date()
            today = date.today()
            if available_from_date < today or available_until_date < today: 
                flash("Dates cannot be in the past.", "error")
                return render_template('list-a-space.html', user = current_user)
            if available_from_date > available_until_date: 
                flash("'Available from' date cannot be after 'Available until' date.", "error")
                return render_template('list-a-space.html', user = current_user)
            new_space = Space(None, name, description, price_per_night, available_from_date, available_until_date, user_id)
            repository.create(new_space)
            return redirect(f'/my-spaces/{user_id}')
        return render_template('list-a-space.html', user=current_user)
    
    @app.route('/edit-space/<int:id>', methods=['GET', 'POST'])
    @login_required
    def edit_space(id):
        user_id = current_user.id
        connection = get_flask_database_connection(app)
        repository = SpaceRepository(connection)
        space = repository.find(id)
        print(space)
        if request.method == 'POST':
            space_id = int(request.form.get('space_id'))
            name = request.form.get('name')
            description = request.form.get('description')
            price_per_night = request.form.get('price_per_night')
            available_from = request.form.get('available_from')
            available_until = request.form.get('available_until')
            available_from_date = datetime.strptime(available_from, "%Y-%m-%d").date()
            available_until_date = datetime.strptime(available_until, "%Y-%m-%d").date()
            price = Decimal(price_per_night)
            today = date.today()
            if available_from_date < today or available_until_date < today: 
                flash("Dates cannot be in the past.", "error")
                updated_space = Space(space_id, name, description, price, available_from_date, available_until_date, user_id)
                return render_template('edit-space.html')
            if available_from_date > available_until_date: 
                flash("'Available from' date cannot be after 'Available until' date.", "error")
                updated_space = Space(space_id, name, description, price, available_from_date, available_until_date, user_id)
                return render_template('edit-space.html')
            updated_space = Space(space_id, name, description, price, available_from_date, available_until_date, user_id)
            repository.update(updated_space)
            return redirect(f'/my-spaces/{user_id}')
        return render_template('edit-space.html', space = space, user=current_user)
    
    @app.route('/my-spaces/<int:id>', methods=['GET'])
    @login_required
    def get_my_spaces(id): 
        if id != int(current_user.id):
            return redirect(url_for("home"))

        connection = get_flask_database_connection(app)
        repository = SpaceRepository(connection)
    
        user_spaces = repository.all_user(id)
        return render_template('my-spaces.html', spaces=user_spaces)


    @app.route('/my-spaces/<int:id>/<int:space_id>', methods=['GET'])
    @login_required
    def get_a_space(id, space_id): 
        if id != int(current_user.id):
            return redirect(url_for("home"))

        connection = get_flask_database_connection(app)
        space_repo = SpaceRepository(connection)
        booking_repo = BookingRepository(connection)
        user_repo = UserRepository(connection)
        
        space_bookings = booking_repo.all_space(space_id) 
        user_space = space_repo.find(space_id)
        
        bookings = booking_repo.all_space(space_id)
        bookings_with_users = []
        for booking in bookings:
            user = user_repo.find(booking.user_id)
            bookings_with_users.append((booking, user)) 

        return render_template('space-listing.html', space=user_space, bookings=bookings_with_users)

    
    @app.route('/my-spaces/<int:id>/<int:space_id>', methods=['POST'])
    @login_required
    def confirm_a_booking(id, space_id): 
        if id != int(current_user.id):
            return redirect(url_for("home"))
        
        booking_id = int(request.form.get('booking_id'))
        
        connection = get_flask_database_connection(app)
        booking_repo = BookingRepository(connection)
        user_repo = UserRepository(connection)
        space_repo = SpaceRepository(connection)
        
        booking = booking_repo.find(booking_id)
        booking_repo.confirm(booking)
        
        user_space = space_repo.find(space_id)
        space_bookings = booking_repo.all_space(space_id)
        
        bookings_with_users = []
        for b in space_bookings:
            booking_user = user_repo.find(b.user_id)
            bookings_with_users.append((b, booking_user))
        
        return render_template('space-listing.html', space=user_space, bookings=bookings_with_users)

    
    @app.route('/book-space/<int:id>', methods=['GET'])
    @login_required
    def get_all_spaces(id): 
        connection = get_flask_database_connection(app)
        repository = SpaceRepository(connection)
        userRepo = UserRepository(connection)
        bookingRepo = BookingRepository(connection)
        
        space = repository.find(id)
        user = userRepo.find(space.user_id)
        
        bookings_space = bookingRepo.all_space(id)
        confirmed_bookings = [booking.booking_date for booking in bookings_space if booking.is_confirmed]
    
        disabled_dates = [booking_date.strftime("%Y-%m-%d") for booking_date in confirmed_bookings]
    
        return render_template('book-space.html', space=space, user=user, disabled_dates=disabled_dates)