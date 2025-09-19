from flask_login import current_user, login_required
from lib.database_connection import get_flask_database_connection
from lib.booking_repository import *
from lib.space_repository import *
from flask import request, redirect, render_template, url_for
from datetime import datetime
from lib.user_repository import UserRepository
import json
def apply_booking_routes(app):
    @app.route('/book-space/<int:space_id>', methods=['POST'])
    @login_required
    def book_a_space(space_id):
        user_id = current_user.id
        connection = get_flask_database_connection(app)
        repository = BookingRepository(connection)
       
        bookings_space = repository.all_space(space_id)
        confirmed_bookings = [booking.booking_date for booking in bookings_space if booking.is_confirmed]

        disabled_dates = [booking_date.strftime("%Y-%m-%d")  for booking_date in confirmed_bookings]

        booking_date = request.form.get('booking_date')
        try:
            booking_date_date = datetime.strptime(booking_date, "%Y-%m-%d").date()
        except Exception as e:
            return f"Invalid booking date format: {e}", 400

        new_booking = Booking(None, space_id, user_id, booking_date_date)
        user_bookings = repository.all_user(user_id)

        for booking in user_bookings:
            if booking.space_id == new_booking.space_id and booking.booking_date == new_booking.booking_date:
                return f'You can only book one date per booking {disabled_dates}', 400

        repository.create(new_booking)
        return redirect(url_for('get_my_bookings', user=current_user, id=user_id, disabled_dates=disabled_dates))

    
    @app.route('/my-bookings/<int:id>', methods=['GET'])
    @login_required
    def get_my_bookings(id): 
        if id != int(current_user.id):
            return redirect(url_for("home"))

        connection = get_flask_database_connection(app)
        repository = BookingRepository(connection)
        space_repository = SpaceRepository(connection)
        user_bookings = repository.all_user(id)
        return render_template('my-bookings.html', user=current_user, bookings=user_bookings, repository=space_repository)

    @app.route('/my-bookings/<int:user_id>/<int:booking_id>', methods=['GET'])
    @login_required
    def get_a_booking(user_id, booking_id): 
        if user_id != int(current_user.id):
            return redirect(url_for("home"))
        connection = get_flask_database_connection(app)
        repository = BookingRepository(connection)
        user_booking = repository.find(booking_id)
        space_repository = SpaceRepository(connection)
        user_repository = UserRepository(connection)
        space = space_repository.find(user_booking.space_id)
        space_user = user_repository.find(space.user_id)
        return render_template('booking.html', logged_user=current_user, user=space_user, booking = user_booking, space = space)

    @app.route('/my-bookings/<int:user_id>/<int:booking_id>/delete', methods=['POST'])
    @login_required
    def delete_a_booking(user_id, booking_id): 
        if user_id != int(current_user.id):
            return redirect(url_for("home"))
        connection = get_flask_database_connection(app)
        repository = BookingRepository(connection)
        repository.delete(booking_id)
        return redirect(url_for('get_my_bookings', user=current_user, id=user_id))

    