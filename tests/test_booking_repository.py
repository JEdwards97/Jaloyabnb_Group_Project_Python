from lib.booking import Booking
from lib.booking_repository import BookingRepository
from datetime import date
"""
When i call all i get all of the booking within in the repo 

"""
def test_get_all_bookings(db_connection):
    db_connection.seed("seeds/jaloya_seed.sql")
    repository = BookingRepository(db_connection)
    result = repository.all()
    expected = [
        Booking(
            id = 1,
            space_id = 2,
            user_id = 1,
            booking_date = date(2025, 9, 20),
            is_confirmed = False
        ),
        Booking(
            id = 2,
            space_id = 2,
            user_id = 3,
            booking_date = date(2025, 9, 21), 
            is_confirmed = False 
        )
    ]
    assert result == expected
"""
Test  when i call find with specific booking id we can find the specific booking
"""

def test_when_find_is_called_the_specific_booking_is_pulled(db_connection):
    db_connection.seed("seeds/jaloya_seed.sql")
    repository = BookingRepository(db_connection)
    result = repository.find(1)
    expected = Booking(
            id = 1,
            space_id = 2,
            user_id = 1,
            booking_date = date(2025, 9, 20),
            is_confirmed = False
        )
    
    assert result == expected

"""
Test  when i call create a new booking is made 
"""

def test_when_create_is_called_new_booking_is_created_and_returned(db_connection):
    db_connection.seed("seeds/jaloya_seed.sql")
    repository = BookingRepository(db_connection)
    new_booking = Booking(None, 1, 1, date(2025, 10, 10))
    repository.create(new_booking)
    result = repository.all()
    expected = [
        Booking(
            id = 1,
            space_id = 2,
            user_id = 1,
            booking_date = date(2025, 9, 20),
            is_confirmed = False
        ),
        Booking(
            id = 2,
            space_id = 2,
            user_id = 3,
            booking_date = date(2025, 9, 21),
            is_confirmed = False
        ),
        Booking(
            id = 3, 
            space_id = 1, 
            user_id = 1,
            booking_date = date(2025, 10, 10), 
            is_confirmed = False
        )
    ]
    assert result == expected

"""
When i call delete, a booking is deleted  

"""

def test_delete_function_correctly_removes_booking(db_connection):
    db_connection.seed("seeds/jaloya_seed.sql")
    repository = BookingRepository(db_connection)
    repository.delete(1)
    result = repository.all()
    expected = [Booking(
            id = 2,
            space_id = 2,
            user_id = 3,
            booking_date = date(2025, 9, 21),
            is_confirmed = False 
        )]
    assert result == expected

"""
When i call update, a booking is updated   

"""
def test_update_function_correctly_updates_space(db_connection):
    db_connection.seed("seeds/jaloya_seed.sql")
    repository = BookingRepository(db_connection)
    booking_to_update = repository.find(1) 
    booking_to_update.space_id = 1
    booking_to_update.user_id = 2
    booking_to_update.booking_date = date(2025, 9, 20)
    booking_to_update.is_confirmed = True
    repository.update(booking_to_update)
    updated_booking = repository.find(1)
    assert updated_booking.space_id == 1 
    assert updated_booking.user_id == 2
    assert updated_booking.booking_date == date(2025, 9, 20)
    assert updated_booking.is_confirmed == True
"""
When i call confirm it just confirms a booking 

"""
def test_update_function_correctly_updates_space(db_connection):
    db_connection.seed("seeds/jaloya_seed.sql")
    repository = BookingRepository(db_connection)
    booking_to_update = repository.find(1) 
    repository.confirm(booking_to_update)
    updated_booking = repository.find(1) 
    assert updated_booking.is_confirmed == True 
