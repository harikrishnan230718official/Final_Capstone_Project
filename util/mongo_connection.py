from pymongo import MongoClient

from util.property_util import PropertyUtil


class MongoConnection:

    client = None
    database = None

    @staticmethod
    def get_database():

        if MongoConnection.database is None:

            properties = PropertyUtil.get_properties()

            client = MongoClient(
                properties["mongo_uri"],
                serverSelectionTimeoutMS=5000
            )

            try:

                client.admin.command("ping")

                MongoConnection.database = client[
                    properties["mongo_database"]
                ]

                MongoConnection.client = client

            except Exception:

                client.close()

                raise

        return MongoConnection.database

    @staticmethod
    def close_connection():

        if MongoConnection.client is not None:

            try:

                MongoConnection.client.close()

            finally:

                MongoConnection.client = None

                MongoConnection.database = None