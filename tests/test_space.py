from lib.space import * 
from datetime import date 
from decimal import Decimal
"""
Space instantiates with correct parameters 

"""
def test_class_instantiates_with_correct_parameters(): 
    space = Space(1, "1 Bedroom Apartment", "Spacious Apartment", Decimal("75.00"), date(2025, 9, 16), date(2025, 9, 20))
    assert space.id == 1 
    assert space.name == "1 Bedroom Apartment"
    assert space.description == "Spacious Apartment"
    assert space.price_per_night == Decimal("75.00")
    assert space.available_from == date(2025, 9, 16)
    assert space.available_until == date(2025, 9, 20)