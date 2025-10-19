import os
import psycopg
from flask import g
from psycopg.rows import dict_row

class DatabaseConnection:
    """
    A helper class to manage PostgreSQL connections for Flask.
    Works locally, in test mode, and on Render using DATABASE_URL.
    """
    DEV_DATABASE_NAME = "JALOYA_BNB"         # local dev database
    TEST_DATABASE_NAME = "JALOYA_BNB_TEST"   # local test database

    def __init__(self, test_mode=False):
        self.test_mode = test_mode
        self.connection = None  # initialize connection
        print("DATABASE_URL =", os.getenv("DATABASE_URL"))

    def connect(self):
        """
        Connect to PostgreSQL.
        Uses DATABASE_URL if present (Render), otherwise local dev/test DB.
        """
        try:
            # Use DATABASE_URL first (Render)
            database_url = os.getenv("DATABASE_URL")
            if database_url:
                dsn = database_url
            else:
                # Fallback to local environment variables
                user = os.getenv("POSTGRES_USER")
                password = os.getenv("POSTGRES_PASSWORD")
                host = os.getenv("POSTGRES_HOST", "localhost")
                port = os.getenv("POSTGRES_PORT", "5432")
                dbname = self._database_name()

                if user and password:
                    dsn = f"postgresql://{user}:{password}@{host}:{port}/{dbname}"
                else:
                    dsn = f"postgresql://{host}:{port}/{dbname}"

            self.connection = psycopg.connect(dsn, row_factory=dict_row)

        except psycopg.OperationalError as e:
            raise Exception(
                f"Couldn't connect to the database! "
                f"Check DATABASE_URL or local credentials. Error: {e}"
            )

    def seed(self, sql_filename):
        """Seed the database from a SQL file."""
        self._check_connection()
        if not os.path.exists(sql_filename):
            raise Exception(f"File {sql_filename} does not exist")
        with self.connection.cursor() as cursor:
            cursor.execute(open(sql_filename, "r").read())
            self.connection.commit()

    def execute(self, query, params=[]):
        """Execute a query with optional parameters and return results."""
        self._check_connection()
        with self.connection.cursor() as cursor:
            cursor.execute(query, params)
            if cursor.description is not None:
                result = cursor.fetchall()
            else:
                result = None
            self.connection.commit()
            return result

    CONNECTION_MESSAGE = (
        "DatabaseConnection.exec_params: Cannot run a SQL query as "
        "the connection to the database was never opened. Did you "
        "call DatabaseConnection.connect() first?"
    )

    def _check_connection(self):
        """Ensure the database connection exists."""
        if self.connection is None:
            raise Exception(self.CONNECTION_MESSAGE)

    def _database_name(self):
        """Return the local database name depending on test mode."""
        return self.TEST_DATABASE_NAME if self.test_mode else self.DEV_DATABASE_NAME


def get_flask_database_connection(app):
    """
    Get a single database connection per Flask request.
    """
    if not hasattr(g, "flask_database_connection"):
        g.flask_database_connection = DatabaseConnection(
            test_mode=((os.getenv("APP_ENV") == "test") or (app.config.get("TESTING") is True))
        )
        g.flask_database_connection.connect()
    return g.flask_database_connection
