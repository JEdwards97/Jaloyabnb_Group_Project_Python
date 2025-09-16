from lib.user import User

class UserRepository:
    """
    Repository class for interacting with the `users` table in the database.
    
    Provides CRUD operations for User objects.
    """
    def __init__(self, connection):
        """
        Initializes the repository with a database connection.

        Args:
            connection: A database connection object with an `execute` method.
        """
        self._connection = connection

    def all(self):
        """
        Retrieves all users from the database.

        Returns:
            List[User]: A list of User objects representing all records in the `users` table.
        """
        rows = self._connection.execute('SELECT * FROM users')
        users = []
        for row in rows:
            users.append(User(
                row["id"],
                row["name"],
                row["dob"],
                row["email"],
                row["phone"],
                None
            ))
        return users

    def find(self, user_id):
        """
        Retrieves a single user by their ID.

        Args:
            user_id (int): The ID of the user to retrieve.

        Returns:
            User or None: The User object if found, otherwise None.
        """
        rows = self._connection.execute(
            'SELECT * FROM users WHERE id = %s', [user_id]
        )
        if not rows:
            return None
        row = rows[0]
        return User(
            row["id"],
            row["name"],
            row["dob"],
            row["email"],
            row["phone"],
            None
        )
        
    def find_by_email(self, email):
        """
        Retrieves a single user by their email.

        Args:
            email (str): The email of the user to retrieve.

        Returns:
            User or None: The User object if found, otherwise None.
        """
        rows = self._connection.execute(
            'SELECT * FROM users WHERE email = %s', [email]
        )
        if not rows:
            return None
        row = rows[0]
        return User(
            row["id"],
            row["name"],
            row["dob"],
            row["email"],
            row["phone"],
            row["password_hash"]
        )

    def create(self, user):
        """
        Inserts a new user into the database. The password should already be hashed.

        Args:
            user (User): The User object to insert.

        Returns:
            User: The same User object with its `id` attribute updated to the generated ID.
        """
        rows = self._connection.execute(
            'INSERT INTO users (name, dob, email, phone, password_hash) VALUES (%s, %s, %s, %s, %s) RETURNING id',
            [user.name, user.dob, user.email, user.phone, user.password_hash]
        )
        row = rows[0]
        user.id = row["id"]
        return user

    def delete(self, user_id):
        """
        Deletes a user from the database by ID.

        Args:
            user_id (int): The ID of the user to delete.

        Returns:
            None
        """
        self._connection.execute(
            'DELETE FROM users WHERE id = %s', [user_id]
        )
        return None
