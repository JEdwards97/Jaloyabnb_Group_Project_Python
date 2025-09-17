import bcrypt
from datetime import date, datetime
import logging
import re

class ValidationError(Exception):
    pass

class User:
    """
    Represents a user in `users` table of the database.

    Attributes:
        id (int): Unique identifier for the user.
        name (str): User's full name.
        email (str): User's email address.
        dob (date): User's date of birth.
        phone (str): User's phone number.
        password_hash (str): Hashed password for authentication.
    """
    
    def __init__(self, id: int, name: str, email: str, dob: date, phone: str, password_hash: str):
        """
        Represents a User interface with a hashed password
        """
        self.id = id
        self.name = name
        self.email = email
        self.dob = dob
        self.phone = phone
        self.password_hash = password_hash

    def __repr__(self) -> str:
        """
        String representation of User with ISO 8601 date standard
        """
        dob = self.dob
        if isinstance(dob, str):
            dob = datetime.strptime(dob, "%Y-%m-%d").date()
        return f"User({self.id}, {self.name}, {self.email}, {dob.strftime('%Y/%m/%d')}, {self.phone})"  

    def __eq__(self, other) -> bool:
        """
        Compare with fields excluding password_hash
        """
        if not isinstance(other, User):
            return False
        return (
            self.id == other.id and
            self.name == other.name and
            self.email == other.email and
            self.dob == other.dob and
            self.phone == other.phone
        )

    @staticmethod
    def validate_password(password: str):
        """
        Checks password meets security rules:
        - Not empty
        - At least 6 characters
        - Contains at least one special character in '!@#$%^&*()-_+=[]{}|:;<>?,./~'
        - Contains at least one number
        
        Raises:
            ValidationError: If security rules not met
        """
        SPECIAL_CHARS = set("!@#$%^&*()-_+=[]{}|:;<>?,./~")
        if not password:
            logging.error("Validation failed: Password cannot be empty")
            raise ValidationError("Password cannot be empty")
        if len(password) < 6:
            logging.error("Validation failed: Password too short")
            raise ValidationError("Password too short")
        if not any(char in SPECIAL_CHARS for char in password):
            logging.error(
                f"Validation failed: Password must contain at least one special character ({''.join(SPECIAL_CHARS)})"
            )
            raise ValidationError(
                "Password must contain at least one special character"
            )
        if not any(char.isdigit() for char in password):
            logging.error("Validation failed: Password must contain a number")
            raise ValidationError("Password must contain a number")
        return True

    def check_password(self, password) -> bool:
        """
        Verifies a plain-text password against the stored hashed password.

        Args:
            password (str): Plain-text password to verify.

        Returns:
            bool: True if the password matches, False otherwise.
        """
        return bcrypt.checkpw(password.encode("utf-8"), self.password_hash)


    def is_valid_name(name) -> bool:
        """
        Validates the user's name.
        
        Raises:
            ValidationError: If the name is empty.
        """
        if not name:
            logging.error("Validation failed: Name cannot be empty")
            raise ValidationError("Name cannot be empty")
        return True
    
    def is_valid_email(email) -> bool:
        """
        Validates the user's email
        
        Raises:
            ValidationError: If the email fails the regex match.
        """
        EMAIL_REGEX = r"^[^@\s]+@[^@\s]+\.[^@\s]+$"
        if re.match(EMAIL_REGEX, email) is None:
            logging.error("Validation failed: invalid email")
            raise ValidationError("Email is invalid")
        return True
    
    def is_valid_dob(dob) -> bool:
        """
        Verifies that the user's DOB:
        - Not in the future
        - Not before 1900
        - User is 18 or over
        
        Raises:
            ValidationError: If the DOB doesn't match the criteria.
        """
        today = date.today()
        min_date = date(1900, 1, 1)
        max_date = today
        eighteenth_birthday = dob.replace(year=dob.year + 18)

        if dob < min_date or dob > max_date:
            logging.error(f"Validation failed: DOB {dob} not in valid range")
            raise ValidationError("DOB is not in a valid range")
        if today < eighteenth_birthday:
            logging.error(f"Validation failed: user with DOB {dob} is not 18 or older")
            raise ValidationError("You must be 18 or older to sign up.")
        return True
    
    def is_valid_phone(phone) -> bool:
        """
        Checks if the phone is valid.
        
        Raises:
            ValidationError: If the phone is empty.
        """
        if not phone:
            logging.error("Validation failed: Phone cannot be empty")
            raise ValidationError("Phone cannot be empty")
        return True
    
    def is_valid(self, name, email, dob, phone):
        """
        Calls validation methods to verify attributes (except password)

        """
        if (self.is_valid_name(name) and self.is_valid_email(email) and self.is_valid_dob(dob) and self.is_valid_phone(phone)):
            return True
    
    @classmethod
    def create(cls, id: int, name: str, email: str, dob: date, phone: str, raw_password: str) -> "User":
        """
        Creates a new User instance from a raw password, hashing it automatically. Checks if password is valid.
        """
        cls.is_valid(cls, name, email, dob, phone)
        cls.validate_password(raw_password)
        password_bytes = raw_password.encode("utf-8")  
        hashed = bcrypt.hashpw(password_bytes, bcrypt.gensalt())
        return cls(id, name, email, dob, phone, hashed)