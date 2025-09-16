from passlib.hash import bcrypt
from datetime import date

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
    
    def __repr__(self):
        return f"User({self.id}, {self.name}, {self.email}, {self.dob.strftime("%Y/%m/%d")}, {self.phone})"

    @classmethod
    def create(cls, id, name, email, dob, phone, raw_password) -> "User":
        """
        Creates a new User instance from a raw password, hashing it automatically.
        """
        hashed = bcrypt.hash(raw_password)
        return cls(id, name, email, dob, phone, hashed)
    
    def check_password(self, password) -> bool:
        """
        Verifies a plain-text password against the stored hashed password.

        Args:
            password (str): Plain-text password to verify.

        Returns:
            bool: True if the password matches, False otherwise.
        """
        return bcrypt.verify(password, self.password_hash)
