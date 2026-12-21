import pyodbc

from util.property_util import PropertyUtil


class DBConnection:

    connection = None

    @staticmethod
    def get_connection():

        if DBConnection.connection is None:

            connection_string = (
                PropertyUtil.get_connection_string()
            )

            DBConnection.connection = pyodbc.connect(
                connection_string,
                autocommit=False,
                timeout=15
            )

        return DBConnection.connection

    @staticmethod
    def close_connection():

        if DBConnection.connection is not None:

            try:

                DBConnection.connection.close()

            finally:

                DBConnection.connection = None