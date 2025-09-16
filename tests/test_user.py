from lib.user import User
from datetime import date

"""
User constructs with an id, name, email, dob, phone, password
"""
def test_user_constructs():
    user = User.create(
        id=1,
        name="Test Name",
        email="test@example.com",
        dob=date(1990, 5, 20),
        phone="01234567890",
        raw_password="my@password1"
    )
    assert user.id == 1
    assert user.name == "Test Name"
    assert user.email == "test@example.com"
    assert user.dob == date(1990, 5, 20)
    assert user.phone == "01234567890"
    assert user.check_password("my@password1")

"""
Checks if password is hashing
"""
def test_user_password_hashing():
    raw_password = "MySecret123!"
    user = User.create(
        id=1,
        name="David",
        email="david@example.com",
        dob=date(1990, 5, 21),
        phone="1234567890",
        raw_password=raw_password
    )
    # The stored hash should NOT equal the raw password
    assert user.password_hash != raw_password
    
    # check_password should return True for the correct password
    assert user.check_password(raw_password) is True
    
    # check_password should return False for an incorrect password
    assert user.check_password("wrongpassword") is False

"""
We can format users to strings nicely
"""
def test_users_format_nicely():
    user = User.create(
        id=1,
        name="Test Name",
        email="test@example.com",
        dob=date(1990, 5, 20),
        phone="01234567890",
        raw_password="my@password1"
    )
    # Unhashed password not included in __repr__
    assert str(user) == "User(1, Test Name, test@example.com, 1990/05/20, 01234567890)"

"""
We can compare two identical user
And have them be equal
"""
def test_users_are_equal():
    # password equality excluded from __eq__
    user1 = User.create(
        id=1,
        name="Test Name",
        email="test@example.com",
        dob=date(1990, 5, 20),
        phone="01234567890",
        raw_password="my@password1"
    )
    user2 = User.create(
        id=1,
        name="Test Name",
        email="test@example.com",
        dob=date(1990, 5, 20),
        phone="01234567890",
        raw_password="my@password1"
    )
    assert user1 == user2

"""
We can test if a user
has valid attributes
"""
def test_user_is_valid():
    # Valid user
    valid_user = User.create(
        id=1,
        name="Alice",
        dob=date(2000, 2, 15),
        email="alice@example.com",
        phone="1234567890",
        raw_password="my@password1"
    )
    assert valid_user.is_valid() == True

def test_user_is_invalid_name():
    # Invalid user: empty name
    invalid_user = User.create(
        id=1,
        name="",
        dob=date(2002, 1, 30),
        email="bob@example.com",
        phone="1234567890",
        raw_password="my@password1"
    )
    assert invalid_user.is_valid() == False

def test_user_is_invalid_email():
    # Invalid user: invalid email
    invalid_user = User.create(
        id=1,
        name="Dana",
        dob=date(1996, 12, 11),
        email="not-an-email",
        phone="1234567890",
        raw_password="my@password1"
    )
    assert invalid_user.is_valid() == False

def test_user_is_invalid_dob():
    # Invalid user: future dob
    invalid_user = User.create(
        id=1,
        name="Charlie",
        dob=date(3000, 5, 21),
        email="charlie@example.com",
        phone="1234567890",
        raw_password="my@password1"
    )
    assert invalid_user.is_valid() == False

def test_user_is_invalid_phone():
    # Invalid user: empty phone
    invalid_user = User.create(
        id=1,
        name="Charlie",
        dob=date(1990, 5, 1),
        email="charlie@example.com",
        phone="",
        raw_password="my@password1"
    )
    assert invalid_user.is_valid() == False

def test_user_is_invalid_password_empty():
    # Invalid user: empty password
    invalid_user = User.create(
        id=1,
        name="Charlie",
        dob=date(1990, 5, 1),
        email="charlie@example.com",
        phone="1234567890",
        raw_password=""
    )
    assert invalid_user.is_valid() == False

def test_user_is_invalid_password_too_short():
    # Invalid user: too short password
    invalid_user = User.create(
        id=1,
        name="Charlie",
        dob=date(1990, 5, 1),
        email="charlie@example.com",
        phone="1234567890",
        raw_password="myp"
    )
    assert invalid_user.is_valid() == False
    
def test_user_is_invalid_password_no_at_char():
    # Invalid user: too short password
    invalid_user = User.create(
        id=1,
        name="Charlie",
        dob=date(1990, 5, 1),
        email="charlie@example.com",
        phone="1234567890",
        raw_password="mypassword1"
    )
    assert invalid_user.is_valid() == False

def test_user_is_invalid_password_no_number():
    # Invalid user: too short password
    invalid_user = User.create(
        id=1,
        name="Charlie",
        dob=date(1990, 5, 1),
        email="charlie@example.com",
        phone="1234567890",
        raw_password="my@password"
    )
    assert invalid_user.is_valid() == False