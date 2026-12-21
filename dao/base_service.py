
from contextlib import contextmanager
from decimal import Decimal, InvalidOperation, ROUND_HALF_UP
from datetime import datetime

from util.db_connection import DBConnection
from dao.activity_log_service import ActivityLogService
from exception.custom_exceptions import *


# Validate text
def text(value):

    if not isinstance(value, str) or not value.strip():
        raise InvalidInputException("Text must not be empty")

    return value.strip()


# Validate numbers
def number(value, zero=False, places=2):

    try:
        amount = Decimal(str(value))

        if not amount.is_finite():
            raise ValueError()

        if amount < 0:
            raise ValueError()

        if not zero and amount == 0:
            raise ValueError()

        amount = amount.quantize(
            Decimal("1").scaleb(-places),
            rounding=ROUND_HALF_UP
        )

        if not zero and amount == 0:
            raise ValueError()

        return amount

    except (InvalidOperation, ValueError, TypeError):
        raise InvalidInputException("Invalid numeric amount")


# Validate ID
def identifier(value):

    if not isinstance(value, int) or isinstance(value, bool) or value <= 0:
        raise InvalidInputException("ID must be a positive integer")

    return value


# Validate dates
def dates(start, end):

    if not isinstance(start, datetime):
        raise InvalidInputException("Invalid start date")

    if not isinstance(end, datetime):
        raise InvalidInputException("Invalid end date")

    if start.tzinfo is not None or end.tzinfo is not None:
        raise InvalidInputException("Use local dates without timezone")

    if end <= start:
        raise InvalidInputException("End date must be after start date")


# Check whether a database record exists
def required(cursor, query, *params):

    cursor.execute(query, *params)

    row = cursor.fetchone()

    if row is None:
        raise RecordNotFoundException("Record not found")

    return row


class BaseService:

    def __init__(self, connection=None, logger=None):

        if connection is None:
            connection = DBConnection.get_connection()

        if logger is None:
            logger = ActivityLogService()

        self.connection = connection
        self.logger = logger

    # Handle database transactions
    @contextmanager
    def transaction(self):

        cursor = self.connection.cursor()

        try:

            yield cursor

            self.connection.commit()

        except Exception:

            self.connection.rollback()

            raise

        finally:

            cursor.close()

    # Save activity log in MongoDB
    def log(self, operation, record_id, actor="Operator", **details):

        try:

            self.logger.log(
                operation,
                record_id,
                actor,
                details
            )

        except Exception as error:

            print(
                "Warning: SQL committed but activity log failed:",
                type(error).__name__
            )

    # Retrieve multiple database records
    def rows(self, query, *params):

        with self.transaction() as cursor:

            cursor.execute(query, *params)

            result = cursor.fetchall()

            return result
