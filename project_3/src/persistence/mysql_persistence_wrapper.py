"""Defines the MySQLPersistenceWrapper class."""

from mysql.connector.pooling import MySQLConnectionPool


class MySQLPersistenceWrapper():
    """Implements the MySQLPersistenceWrapper class."""

    def __init__(self, config:dict)->None:
        self._db_config = config["db"]

        self._db_pool = MySQLConnectionPool(
            pool_name=self._db_config["pool"]["pool_name"],
            pool_size=self._db_config["pool"]["pool_size"],
            pool_reset_session=self._db_config["pool"]["pool_reset_session"],
            connection_timeout=self._db_config["pool"]["connection_timeout"],
            autocommit=self._db_config["pool"]["autocommit"],
            host=self._db_config["connection"]["host"],
            port=self._db_config["connection"]["port"],
            database=self._db_config["connection"]["database"],
            user=self._db_config["connection"]["user"],
            password=self._db_config["connection"]["password"]
        )

        self._SELECT_ALL_EXPENSES = f'SELECT expenses.id, date, category, amount ' \
                                    f'FROM expenses, categories ' \
                                    f'WHERE expenses.fk_category = categories.id'

        self._SELECT_CATEGORY = f'SELECT id FROM categories ' \
                                f'WHERE category = %s'

        self._INSERT_CATEGORY = f'INSERT INTO categories (category) ' \
                                f'VALUES (%s)'

        self._INSERT_EXPENSE = f'INSERT INTO expenses (fk_category, date, amount) ' \
                               f'VALUES (%s, %s, %s)'

    def get_all_expenses(self):
        with self._db_pool.get_connection() as connection:
            try:
                with connection.cursor(prepared=True) as cursor:
                    cursor.execute(self._SELECT_ALL_EXPENSES)
                    return cursor.fetchall()

            except Exception as e:
                print(f'Problem accessing database: {e}')

    def save_expense(self, expense:dict)->None:
        """Saves an expense to the database."""

        with self._db_pool.get_connection() as connection:
            with connection.cursor(prepared=True) as cursor:
                cursor.execute(self._SELECT_CATEGORY,
                               (expense["category"],))

                category = cursor.fetchone()

                if category is None:
                    cursor.execute(self._INSERT_CATEGORY,
                                   (expense["category"],))
                    category_id = cursor.lastrowid
                else:
                    category_id = category[0]

                cursor.execute(self._INSERT_EXPENSE,
                               (category_id, expense["date"],
                                expense["amount"]))

                connection.commit()