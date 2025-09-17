from lib.user import User
from datetime import date
import pytest
from lib.user import User, ValidationError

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
    raw_password = "MySecret123@!"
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
    valid_user = User.create(
        id=1,
        name="Alice",
        dob=date(2000, 2, 15),
        email="alice@example.com",
        phone="1234567890",
        raw_password="my@password1"
    )
    assert valid_user.is_valid() == True

"""
Invalid user: empty name
"""
def test_user_is_invalid_name():
    invalid_user = User.create(
        id=1,
        name="",
        dob=date(2002, 1, 30),
        email="bob@example.com",
        phone="1234567890",
        raw_password="my@password1"
    )
    with pytest.raises(ValidationError) as exc_info:
        invalid_user.is_valid_name()
    
    assert str(exc_info.value) == "Name cannot be empty"

"""
Invalid user: invalid email
"""
def test_user_is_invalid_email():
    invalid_user = User.create(
        id=1,
        name="Dana",
        dob=date(1996, 12, 11),
        email="not-an-email",
        phone="1234567890",
        raw_password="my@password1"
    )
    with pytest.raises(ValidationError) as exc_info:
        invalid_user.is_valid_email()
    
    assert str(exc_info.value) == "Email is invalid"

"""
Invalid user: invalid email, no @ char
"""
def test_user_is_invalid_email_no_at_char():
    invalid_user = User.create(
        id=1,
        name="Dana",
        dob=date(1996, 12, 11),
        email="dana.com",
        phone="1234567890",
        raw_password="my@password1"
    )
    with pytest.raises(ValidationError) as exc_info:
        invalid_user.is_valid_email()
    
    assert str(exc_info.value) == "Email is invalid"

"""
Invalid user: invalid email, no end domain
"""
def test_user_is_invalid_email_no_domain():
    invalid_user = User.create(
        id=1,
        name="Dana",
        dob=date(1996, 12, 11),
        email="dana@com",
        phone="1234567890",
        raw_password="my@password1"
    )
    with pytest.raises(ValidationError) as exc_info:
        invalid_user.is_valid_email()
    
    assert str(exc_info.value) == "Email is invalid"

"""
Invalid user: future dob
"""
def test_user_is_invalid_dob_future():
    invalid_user = User.create(
        id=1,
        name="Charlie",
        dob=date(3000, 5, 21),
        email="charlie@example.com",
        phone="1234567890",
        raw_password="my@password1"
    )
    with pytest.raises(ValidationError) as exc_info:
        invalid_user.is_valid_dob()
    
    assert str(exc_info.value) == "DOB is not in a valid range"

"""
Invalid user: dob far into past
"""
def test_user_is_invalid_dob_past():
    invalid_user = User.create(
        id=1,
        name="Charlie",
        dob=date(1899, 5, 21),
        email="charlie@example.com",
        phone="1234567890",
        raw_password="my@password1"
    )
    with pytest.raises(ValidationError) as exc_info:
        invalid_user.is_valid_dob()
    
    assert str(exc_info.value) == "DOB is not in a valid range"

"""
Invalid user: empty phone
"""
def test_user_is_invalid_phone():
    invalid_user = User.create(
        id=1,
        name="Charlie",
        dob=date(1990, 5, 1),
        email="charlie@example.com",
        phone="",
        raw_password="my@password1"
    )
    with pytest.raises(ValidationError) as exc_info:
        invalid_user.is_valid_phone()
    
    assert str(exc_info.value) == "Phone cannot be empty"


"""
Invalid user: password empty
"""
def test_user_is_invalid_password_empty():
    # Invalid user: empty password
    with pytest.raises(ValidationError) as exc_info:
        User.create(id=1, name="Charlie", dob=date(1990,5,1),
                    email="charlie@example.com", phone="1234567890", raw_password="")
    
    assert str(exc_info.value) == "Password cannot be empty"

"""
Invalid user: password too short (< 6 characters)
"""
def test_user_is_invalid_password_too_short():
    with pytest.raises(ValidationError) as exc_info:
        User.create(id=1, name="Charlie", dob=date(1990,5,1),
                    email="charlie@example.com", phone="1234567890", raw_password="myp")
    
    assert str(exc_info.value) == "Password too short"

"""
Invalid user:password without an '@' character
"""
def test_user_is_invalid_password_no_at_char():
    with pytest.raises(ValidationError) as exc_info:
        User.create(id=1, name="Charlie", dob=date(1990,5,1),
                    email="charlie@example.com", phone="1234567890", raw_password="mypassword1")
    
    assert str(exc_info.value) == "Password must contain at least one special character"

"""
Invalid user: password doesn't contain a number
"""
def test_user_is_invalid_password_no_number():
    with pytest.raises(ValidationError) as exc_info:
        User.create(id=1, name="Charlie", dob=date(1990,5,1),
                    email="charlie@example.com", phone="1234567890", raw_password="mypassword@my")
    
    assert str(exc_info.value) == "Password must contain a number"