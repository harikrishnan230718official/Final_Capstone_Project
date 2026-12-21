from util.db_connection import DBConnection
from util.mongo_connection import MongoConnection

if __name__ == '__main__':
    try:
        c=DBConnection.get_connection().cursor()
        try:
            print('SQL Server:',c.execute('SELECT DB_NAME()').fetchone()[0])
            print('Stations:',c.execute('SELECT COUNT(*) FROM Station').fetchone()[0])
        finally:
            c.close()
    finally:
        DBConnection.close_connection()
    try:
        print('MongoDB:',MongoConnection.get_database().name)
    finally:
        MongoConnection.close_connection()
