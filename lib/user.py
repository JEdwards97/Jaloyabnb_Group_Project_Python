import bcrypt
from datetime import date, datetime
import re
import logging

class ValidationError(Exception):
    """Custom exception raised when user input fails validation."""
    pass


class User:
    """
    Represents a user in the `users` table of the database.

    Attributes:
        id (int): Unique identifier for the user.
        name (str): User's full name.
        email (str): User's email address.
        dob (date): User's date of birth.
        phone (str): User's phone number.
        password_hash (bytes): Hashed password for authentication.
    """

    def __init__(self, id: int, name: str, email: str, dob: date, phone: str, password_hash: bytes):
        """
        Initialize a new User instance.

        Args:
            id (int): User ID.
            name (str): Full name.
            email (str): Email address.
            dob (date): Date of birth.
            phone (str): Phone number.
            password_hash (bytes): Hashed password.
        """
        self.id = id
        self.name = name
        self.email = email
        self.dob = dob
        self.phone = phone
        self.password_hash = password_hash

    def __repr__(self) -> str:
        """
        Return a string representation of the User instance
        with ISO 8601 date formatting.

        Returns:
            str: User object formatted as a string.
        """
        dob = self.dob
        if isinstance(dob, str):
            dob = datetime.strptime(dob, "%Y-%m-%d").date()
        return f"User({self.id}, {self.name}, {self.email}, {dob.strftime('%Y/%m/%d')}, {self.phone})"

    def __eq__(self, other) -> bool:
        """
        Compare two User instances for equality (ignores password_hash).

        Args:
            other (User): Another User object.

        Returns:
            bool: True if equal, False otherwise.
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

    # ---------- Password Handling ----------
    @staticmethod
    def validate_password(password: str):
        """
        Validate password against security rules:
        - Not empty
        - At least 6 characters
        - Contains at least one special character
        - Contains at least one number

        Args:
            password (str): Plain-text password.

        Raises:
            ValidationError: If password does not meet requirements.

        Returns:
            bool: True if valid.
        """
        SPECIAL_CHARS = set("!@#$%^&*()-_+=[]{}|:;<>?,./~")
        if not password:
            raise ValidationError("Password cannot be empty")
        if len(password) < 6:
            raise ValidationError("Password too short")
        if not any(char in SPECIAL_CHARS for char in password):
            raise ValidationError("Password must contain at least one special character")
        if not any(char.isdigit() for char in password):
            raise ValidationError("Password must contain a number")
        return True

    def check_password(self, password: str) -> bool:
        """
        Verify a plain-text password against the stored hashed password.

        Args:
            password (str): Plain-text password.

        Returns:
            bool: True if the password matches, False otherwise.
        """
        return bcrypt.checkpw(password.encode("utf-8"), self.password_hash)

    # ---------- Field Validators ----------
    @staticmethod
    def is_valid_name(name: str) -> bool:
        """
        Validate the user's name.

        Args:
            name (str): Full name.

        Raises:
            ValidationError: If name is empty.

        Returns:
            bool: True if valid.
        """
        if not name:
            raise ValidationError("Name cannot be empty")
        return True

    @staticmethod
    def is_valid_email(email: str) -> bool:
        """
        Validate the user's email.

        Args:
            email (str): Email address.

        Raises:
            ValidationError: If email format is invalid.

        Returns:
            bool: True if valid.
        """
        EMAIL_REGEX = r"^[^@\s]+@[^@\s]+\.[^@\s]+$"
        if re.match(EMAIL_REGEX, email) is None:
            raise ValidationError("Email is invalid")
        return True

    @staticmethod
    def is_valid_dob(dob: date) -> bool:
        """
        Validate the user's date of birth:
        - Not before 1900
        - Not in the future
        - User must be at least 18 years old

        Args:
            dob (date): Date of birth.

        Raises:
            ValidationError: If invalid.

        Returns:
            bool: True if valid.
        """
        today = date.today()
        min_date = date(1900, 1, 1)
        if dob < min_date or dob > today:
            raise ValidationError("DOB is not in a valid range")

        eighteenth_birthday = dob.replace(year=dob.year + 18)
        if today < eighteenth_birthday:
            raise ValidationError("You must be 18 or older to sign up.")
        return True

    @staticmethod
    def is_valid_phone(phone: str) -> bool:
        """
        Validate the user's phone number.

        Args:
            phone (str): Phone number.

        Raises:
            ValidationError: If empty.

        Returns:
            bool: True if valid.
        """
        if not phone:
            raise ValidationError("Phone cannot be empty")
        return True

    @staticmethod
    def is_valid(name, email, dob, phone) -> bool:
        """
        Validate multiple user attributes together.

        Args:
            name (str): Full name.
            email (str): Email address.
            dob (date): Date of birth.
            phone (str): Phone number.

        Returns:
            bool: True if all fields are valid.
        """
        User.is_valid_name(name)
        User.is_valid_email(email)
        User.is_valid_dob(dob)
        User.is_valid_phone(phone)
        return True

    # ---------- Factory Method ----------
    @classmethod
    def create(cls, id: int, name: str, email: str, dob: date, phone: str, raw_password: str) -> "User":
        """
        Create a new User instance from raw input, hashing the password automatically.

        Args:
            id (int): User ID.
            name (str): Full name.
            email (str): Email address.
            dob (date): Date of birth.
            phone (str): Phone number.
            raw_password (str): Plain-text password.

        Returns:
            User: A new User instance.

        Raises:
            ValidationError: If validation fails.
        """
        cls.is_valid(name, email, dob, phone)
        cls.validate_password(raw_password)
        password_bytes = raw_password.encode("utf-8")
        hashed = bcrypt.hashpw(password_bytes, bcrypt.gensalt())
        return cls(id, name, email, dob, phone, hashed)
