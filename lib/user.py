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

    @classmethod
    def create(cls, id: int, name: str, email: str, dob: date, phone: str, raw_password: str) -> "User":
        """
        Creates a new User instance from a raw password, hashing it automatically. Checks if password is valid.
        """
        cls.validate_password(raw_password)
        password_bytes = raw_password.encode("utf-8")  
        hashed = bcrypt.hashpw(password_bytes, bcrypt.gensalt())
        return cls(id, name, email, dob, phone, hashed)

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


    def is_valid_name(self) -> bool:
        """
        Validates the user's name.
        
        Raises:
            ValidationError: If the name is empty.
        """
        if not self.name:
            logging.error("Validation failed: Name cannot be empty")
            raise ValidationError("Name cannot be empty")
        return True
    
    def is_valid_email(self) -> bool:
        """
        Validates the user's email
        
        Raises:
            ValidationError: If the email fails the regex match.
        """
        EMAIL_REGEX = r"^[^@\s]+@[^@\s]+\.[^@\s]+$"
        if re.match(EMAIL_REGEX, self.email) is None:
            logging.error("Validation failed: invalid email")
            raise ValidationError("Email is invalid")
        return True
    
    def is_valid_dob(self) -> bool:
        """
        Verifies that the user's DOB:
        - Not in the future
        - Not before 1900
        
        Raises:
            ValidationError: If the DOB doesn't match the criteria.
        """
        today = date.today()
        min_date = date(1900, 1, 1)
        max_date = today

        if self.dob < min_date or self.dob > max_date:
            logging.error(f"Validation failed: DOB {self.dob} not in valid range")
            raise ValidationError("DOB is not in a valid range")
        return True
    
    def is_valid_phone(self) -> bool:
        """
        Checks if the phone is valid.
        
        Raises:
            ValidationError: If the phone is empty.
        """
        if not self.phone:
            logging.error("Validation failed: Phone cannot be empty")
            raise ValidationError("Phone cannot be empty")
        return True
    
    def is_valid(self):
        """
        Calls validation methods to verify attributes (except password)

        """
        if (self.is_valid_name() and self.is_valid_email() and self.is_valid_dob() and self.is_valid_phone()):
            return True