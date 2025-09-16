from lib.user_repository import UserRepository
from lib.user import User
from datetime import date

"""
When we call UserRepository#all
We get a list of User objects reflecting the seed data.
"""
def test_get_all_records(db_connection): # See conftest.py to learn what `db_connection` is.
    db_connection.seed("seeds/jaloya_seed.sql") # Seed our database with some test data
    repository = UserRepository(db_connection) # Create a new UserRepository

    users = repository.all() # Get all users

    # Assert on the results
    assert users == [
        User(1, "Jack", date(1997, 3, 22), "jedwards@gmail.com", "01234567890", None),
        User(2, "Yanis", date(2001, 11, 13), "yaityounes@gmail.com", "01234567891", None),
        User(3, "Lorik", date(2000, 11, 30), "lhaxhija@gmail.com", "01234567892", None),
    ]

"""
When we call UserRepository#find
We get a single User object reflecting the seed data.
"""
def test_get_single_user(db_connection):
    db_connection.seed("seeds/jaloya_seed.sql")
    repository = UserRepository(db_connection)

    user = repository.find(2)
    assert user == User(2, "Yanis", date(2001, 11, 13), "yaityounes@gmail.com", "01234567891", None)


"""
When we call UserRepository#create
We get a new record in the database.
"""
def test_create_user(db_connection):
    db_connection.seed("seeds/jaloya_seed.sql")
    repository = UserRepository(db_connection)

    new_user = User(None, "Alice", "alice@example.com",  date(1995, 5, 15), "01234567893", None)
    created_user = repository.create(new_user)

    # Assuming the database auto-increments the ID
    assert created_user.id is not None
    assert created_user.name == "Alice"

    all_users = repository.all()
    assert len(all_users) == 4  # 3 seed users + 1 new


"""
When we call UserRepository#delete
We remove a record from the database.
"""
def test_delete_user(db_connection):
    db_connection.seed("seeds/jaloya_seed.sql")
    repository = UserRepository(db_connection)

    repository.delete(2)  # Delete Yanis

    all_users = repository.all()
    assert all_users == [
        User(1, "Jack", date(1997, 3, 22), "jedwards@gmail.com", "01234567890", None),
        User(3, "Lorik", date(2000, 11, 30), "lhaxhija@gmail.com", "01234567892", None),
    ]