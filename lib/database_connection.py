import os, psycopg
from flask import g
from psycopg.rows import dict_row


# This class helps us interact with the database.
# It wraps the underlying psycopg library that we are using.

# If the below seems too complex right now, that's OK.
# That's why we have provided it!
class DatabaseConnection:
    # VVV CHANGE BOTH OF THESE VVV
    DEV_DATABASE_NAME = "JALOYA_BNB"
    TEST_DATABASE_NAME = "JALOYA_BNB_TEST"

    def __init__(self, test_mode=False):
        self.test_mode = test_mode

    # This method connects to PostgreSQL using the psycopg library. We connect
    # to localhost and select the database name given in argument.
    def connect(self):
        try:
            # Use Render DATABASE_URL if available
            database_url = os.getenv("DATABASE_URL")
            if database_url:
                dsn = database_url
            else:
                user = os.getenv("POSTGRES_USER")
                password = os.getenv("POSTGRES_PASSWORD")
                host = os.getenv("POSTGRES_HOST", "localhost")
                dbname = self._database_name()
                port = os.getenv("POSTGRES_PORT", "5432")

                if user and password:
                    dsn = f"postgresql://{user}:{password}@{host}:{port}/{dbname}"
                else:
                    dsn = f"postgresql://{host}:{port}/{dbname}"

            self.connection = psycopg.connect(dsn, row_factory=dict_row)
        except psycopg.OperationalError as e:
            raise Exception(
                f"Couldn't connect to the database! "
                f"Did you set the right credentials and database URL? Error: {e}"
                )


    # This method seeds the database with the given SQL file.
    # We use it to set up our database ready for our tests or application.
    def seed(self, sql_filename):
        self._check_connection()
        if not os.path.exists(sql_filename):
            raise Exception(f"File {sql_filename} does not exist")
        with self.connection.cursor() as cursor:
            cursor.execute(open(sql_filename, "r").read())
            self.connection.commit()

    # This method executes an SQL query on the database.
    # It allows you to set some parameters too. You'll learn about this later.
    def execute(self, query, params=[]):
        self._check_connection()
        with self.connection.cursor() as cursor:
            cursor.execute(query, params)
            if cursor.description is not None:
                result = cursor.fetchall()
            else:
                result = None
            self.connection.commit()
            return result

    CONNECTION_MESSAGE = '' \
        'DatabaseConnection.exec_params: Cannot run a SQL query as ' \
        'the connection to the database was never opened. Did you ' \
        'make sure to call first the method DatabaseConnection.connect` ' \
        'in your app.py file (or in your tests)?'

    # This private method checks that we're connected to the database.
    def _check_connection(self):
        if self.connection is None:
            raise Exception(self.CONNECTION_MESSAGE)

    # This private method returns the name of the database we should use.
    def _database_name(self):
        if self.test_mode:
            return self.TEST_DATABASE_NAME
        else:
            return self.DEV_DATABASE_NAME

# This function integrates with Flask to create one database connection that
# Flask request can use. To see how to use it, look at example_routes.py
def get_flask_database_connection(app):
    if not hasattr(g, 'flask_database_connection'):
        g.flask_database_connection = DatabaseConnection(
            test_mode=((os.getenv('APP_ENV') == 'test') or (app.config['TESTING'] == True))
        )
        g.flask_database_connection.connect()
    return g.flask_database_connection
