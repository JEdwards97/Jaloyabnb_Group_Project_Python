from lib.space_repository import * 
from lib.space import Space 
from decimal import Decimal
from datetime import date
"""
When i call all i get all of the spaces within in the repo 

"""
def test_get_all_spaces(db_connection):
    db_connection.seed("seeds/jaloya_seed.sql")
    repository = SpaceRepository(db_connection)
    result = repository.all()
    expected = [
        Space(
            id = 1,
            name="2 bedroom cottage",
            description="nice 2 bedroom cottage",
            price_per_night=Decimal("125.00"),
            available_from=date(2025, 9, 19),
            available_until=date(2025, 9, 21),
            location = "Sheffield",
            user_id=1
        ),
        Space(
            id = 2, 
            name="1 bedroom apartment",
            description="nice 1 bedroom apartment",
            price_per_night=Decimal("85.00"),
            available_from=date(2025, 10, 11),
            available_until=date(2025, 10, 15),
            location = "Leeds",
            user_id=1

        )
    ]
    assert result == expected
"""
Test  when i call find with specific id we can find the specific space
"""

def test_when_find_is_called_the_specific_space_is_pulled(db_connection):
    db_connection.seed("seeds/jaloya_seed.sql")
    repository = SpaceRepository(db_connection)
    result = repository.find(1)
    expected = Space(
            id = 1,
            name="2 bedroom cottage",
            description="nice 2 bedroom cottage",
            price_per_night=Decimal("125.00"),
            available_from=date(2025, 9, 19),
            available_until=date(2025, 9, 21),
            location = "Sheffield",
            user_id=1

        )
    
    assert result == expected

"""
Test  when i call create a new listing is made 
"""

def test_when_create_is_called_new_space_is_created_and_returned(db_connection):
    db_connection.seed("seeds/jaloya_seed.sql")
    repository = SpaceRepository(db_connection)
    new_space = Space(None, "4 Bedroom Penthouse", "9th floor penthouse", Decimal("199.00"), date(2025, 10, 1), date(2025, 10, 10), "Sheffield", 1)
    repository.create(new_space)
    result = repository.all()
    expected = [
        Space(
            id = 1,
            name="2 bedroom cottage",
            description="nice 2 bedroom cottage",
            price_per_night=Decimal("125.00"),
            available_from=date(2025, 9, 19),
            available_until=date(2025, 9, 21),
            location = "Sheffield",
            user_id=1
        ),
        Space(
            id = 2, 
            name="1 bedroom apartment",
            description="nice 1 bedroom apartment",
            price_per_night=Decimal("85.00"),
            available_from=date(2025, 10, 11),
            available_until=date(2025, 10, 15),
            location = "Leeds",
            user_id=1
        ), 
        Space(
            id = 3, 
            name="4 Bedroom Penthouse",
            description="9th floor penthouse",
            price_per_night=Decimal("199.00"),
            available_from=date(2025, 10, 1),
            available_until=date(2025, 10, 10),
            location = "Sheffield",
            user_id=1
        )
    ]
    print(f"EXPECTED HERE{result}")
    print(f"EXPECTED HERE{expected}")
    assert result == expected

"""
When i call delete, a space is deleted from the return 

"""

def test_delete_function_correctly_removes_space(db_connection):
    db_connection.seed("seeds/jaloya_seed.sql")
    repository = SpaceRepository(db_connection)
    repository.delete(1)
    result = repository.all()
    expected = [
        Space(
            id = 2, 
            name="1 bedroom apartment",
            description="nice 1 bedroom apartment",
            price_per_night=Decimal("85.00"),
            available_from=date(2025, 10, 11),
            available_until=date(2025, 10, 15),
            location = "Leeds",
            user_id=1
        )
    ]
    assert result == expected

"""
When i call update, a space is updated in the database

"""

def test_update_function_correctly_updates_space(db_connection):
    db_connection.seed("seeds/jaloya_seed.sql")
    repository = SpaceRepository(db_connection)
    space_to_update = repository.find(1)
    space_to_update.name = "Updated Apartment Name"
    space_to_update.description = "Updated description of the space"
    space_to_update.price_per_night = Decimal("120.00")
    space_to_update.available_from = date(2025, 12, 1)
    space_to_update.available_until = date(2025, 12, 10)
    space_to_update.location = 'Sheffield'
    space_to_update.user_id=1
    repository.update(space_to_update)
    updated_space = repository.find(1) 
    assert updated_space.name == "Updated Apartment Name"
    assert updated_space.description == "Updated description of the space"
    assert updated_space.price_per_night == Decimal("120.00")
    assert updated_space.available_from == date(2025, 12, 1)
    assert updated_space.available_until == date(2025, 12, 10)
    assert updated_space.location == 'Sheffield'
    assert updated_space.user_id == 1

def test_find_by_location(db_connection):
    db_connection.seed("seeds/jaloya_seed.sql")
    repository = SpaceRepository(db_connection)
    result = repository.find_by_location('sheff')
    print(result)
    assert result[0].name == "2 bedroom cottage"
    assert result[0].location == "Sheffield"
