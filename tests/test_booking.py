from lib.booking import * 
from datetime import date 
"""
Booking instantiates with correct parameters 
"""
def test_booking_class_instantiates_with_correct_parameters(): 
    booking = Booking(1, 1, 1, date(2025, 9, 16))
    assert booking.id == 1 
    assert booking.space_id == 1
    assert booking.user_id == 1
    assert booking.booking_date == date(2025, 9, 16)


"""
Test REPR function outputs correctly 
"""
def test_space_repr():
    booking = Booking(
        None,
        space_id = 1,
        user_id = 1,
        booking_date = date(2025, 9, 16)
    )
    expect = "Booking(1, 1, 2025-09-16)"
    assert repr(booking) == expect