from lib.user import User


class UserRepository:
    """Repository for interacting with the `users` table."""
    
    def __init__(self, connection):
        """Initialize with a database connection."""
        self._connection = connection