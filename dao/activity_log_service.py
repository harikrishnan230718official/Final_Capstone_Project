
from datetime import datetime, timezone
from util.mongo_connection import MongoConnection


class ActivityLogService:

    def __init__(self, collection=None):
        self.collection = collection

    # Get MongoDB collection
    def get_collection(self):

        if self.collection is None:
            database = MongoConnection.get_database()
            self.collection = database['activity_logs']

        return self.collection

    # Insert an activity log
    def log(self, operation, record_id, performed_by, details):

        collection = self.get_collection()

        log_data = {
            'operation': operation,
            'record_id': record_id,
            'performed_by': performed_by,
            'timestamp': datetime.now(timezone.utc),
            'details': details
        }

        result = collection.insert_one(log_data)

        return result

    # Search activity logs
    def find_logs(self, record_id=None, start=None, end=None):

        collection = self.get_collection()

        query = {}

        if record_id is not None:
            query['record_id'] = record_id

        if start is not None or end is not None:

            date_condition = {}

            if start is not None:
                date_condition['$gte'] = start

            if end is not None:
                date_condition['$lt'] = end

            query['timestamp'] = date_condition

        logs = collection.find(query)

        logs = logs.sort('timestamp', -1)

        return list(logs)

    # Count operations
    def operation_counts(self):

        collection = self.get_collection()

        pipeline = [
            {
                '$group': {
                    '_id': '$operation',
                    'count': {'$sum': 1}
                }
            },
            {
                '$sort': {
                    'count': -1
                }
            }
        ]

        result = collection.aggregate(pipeline)

        return list(result)
