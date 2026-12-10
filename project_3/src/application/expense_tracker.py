"""Contains definition for ExpenseTracker class."""

from persistence.file_persister import FilePersister
from persistence.mysql_persistence_wrapper import MySQLPersistenceWrapper


class ExpenseTracker:
    """Defines ExpenseTracker class."""

    def __init__(self, config:dict):
        self._file_persister = FilePersister()
        self._db_persister = MySQLPersistenceWrapper(config)

    def create_expense_file(self, filename:str)->None:
        self._file_persister.create_expense_file(filename=filename)

    def save_expense(self, expense:dict, storage:str)->None:
        if storage == "1" or storage == "3":
            self._file_persister.save_expense(expense)

        if storage == "2" or storage == "3":
            self._db_persister.save_expense(expense)

    def select_expense_file(self, filename:str)->None:
        self._file_persister.select_expense_file(filename)

    def get_expenses(self, storage:str="1"):
        if storage == "2":
            results = self._db_persister.get_all_expenses()
            expenses = []

            for row in results:
                expense = {}
                expense["date"] = str(row[1])
                expense["category"] = row[2]
                expense["amount"] = float(row[3])
                expenses.append(expense)

            return expenses

        return self._file_persister.get_expenses()