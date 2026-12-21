
from dao.base_service import *
from dao.interfaces import IChargerService
from entity.charger import Charger


class ChargerService(BaseService, IChargerService):

    # Validate charger details
    def validate(self, item):

        item.station_id = identifier(item.station_id)
        item.connector_type_id = identifier(item.connector_type_id)
        item.charger_code = text(item.charger_code)
        item.power_rating_kw = number(item.power_rating_kw)
        item.tariff_per_kwh = number(item.tariff_per_kwh)
        item.status = text(item.status)

        if item.status not in ("Available", "Maintenance", "Inactive"):
            raise InvalidInputException("Invalid charger status")

    # Add charger
    def add_charger(self, item):

        self.validate(item)

        with self.transaction() as cursor:

            # Check station
            cursor.execute(
                "SELECT StationID FROM Station WHERE StationID=? AND Status='Active'",
                item.station_id
            )

            result = cursor.fetchone()

            if result is None:
                raise RecordNotFoundException("Active station not found")

            # Check connector type
            cursor.execute(
                "SELECT ConnectorTypeID FROM ConnectorType WHERE ConnectorTypeID=?",
                item.connector_type_id
            )

            result = cursor.fetchone()

            if result is None:
                raise RecordNotFoundException("Connector type not found")

            # Insert charger
            query = """
                INSERT INTO Charger
                (StationID, ConnectorTypeID, ChargerCode,
                 PowerRatingKW, TariffPerKWh, Status)
                OUTPUT INSERTED.ChargerID
                VALUES (?, ?, ?, ?, ?, ?)
            """

            cursor.execute(
                query,
                item.station_id,
                item.connector_type_id,
                item.charger_code,
                item.power_rating_kw,
                item.tariff_per_kwh,
                item.status
            )

            result = cursor.fetchone()

            record_id = result[0]

        item.charger_id = record_id

        self.log("ADD_CHARGER", record_id)

        return item

    # Get all chargers
    def get_all_chargers(self):

        query = "SELECT * FROM Charger ORDER BY ChargerID"

        rows = self.rows(query)

        chargers = []

        for row in rows:
            charger = Charger(*row)
            chargers.append(charger)

        return chargers

    # Update charger
    def update_charger(self, item):

        self.validate(item)

        record_id = identifier(item.charger_id)

        with self.transaction() as cursor:

            # Check charger exists
            cursor.execute(
                "SELECT ChargerID FROM Charger WITH (UPDLOCK, HOLDLOCK) WHERE ChargerID=?",
                record_id
            )

            result = cursor.fetchone()

            if result is None:
                raise RecordNotFoundException("Charger not found")

            # Check station exists and is active
            cursor.execute(
                "SELECT StationID FROM Station WHERE StationID=? AND Status='Active'",
                item.station_id
            )

            result = cursor.fetchone()

            if result is None:
                raise RecordNotFoundException("Active station not found")

            # Check connector type
            cursor.execute(
                "SELECT ConnectorTypeID FROM ConnectorType WHERE ConnectorTypeID=?",
                item.connector_type_id
            )

            result = cursor.fetchone()

            if result is None:
                raise RecordNotFoundException("Connector type not found")

            # Check open reservations
            cursor.execute(
                """
                SELECT 1 FROM Reservation
                WHERE ChargerID=?
                AND Status IN ('Requested', 'Confirmed')
                """,
                record_id
            )

            result = cursor.fetchone()

            if result is not None:
                raise InvalidInputException(
                    "Charger has open reservations"
                )

            # Update charger
            query = """
                UPDATE Charger
                SET StationID=?,
                    ConnectorTypeID=?,
                    ChargerCode=?,
                    PowerRatingKW=?,
                    TariffPerKWh=?,
                    Status=?
                WHERE ChargerID=?
            """

            cursor.execute(
                query,
                item.station_id,
                item.connector_type_id,
                item.charger_code,
                item.power_rating_kw,
                item.tariff_per_kwh,
                item.status,
                record_id
            )

        self.log("UPDATE_CHARGER", record_id)

        return item

    # Remove charger (soft delete)
    def remove_charger(self, record_id):

        record_id = identifier(record_id)

        with self.transaction() as cursor:

            # Check charger exists
            cursor.execute(
                "SELECT ChargerID FROM Charger WITH (UPDLOCK, HOLDLOCK) WHERE ChargerID=?",
                record_id
            )

            result = cursor.fetchone()

            if result is None:
                raise RecordNotFoundException("Charger not found")

            # Check open reservations
            cursor.execute(
                """
                SELECT 1 FROM Reservation
                WHERE ChargerID=?
                AND Status IN ('Requested', 'Confirmed')
                """,
                record_id
            )

            result = cursor.fetchone()

            if result is not None:
                raise InvalidInputException(
                    "Charger has open reservations"
                )

            # Change status to Inactive
            cursor.execute(
                "UPDATE Charger SET Status='Inactive' WHERE ChargerID=?",
                record_id
            )

        self.log("REMOVE_CHARGER", record_id)

        return True

    # Search chargers by city and connector type
    def search_chargers(self, city, connector_type_id):

        city = text(city)
        connector_type_id = identifier(connector_type_id)

        query = """
            SELECT c.*
            FROM Charger c
            JOIN Station s
                ON c.StationID = s.StationID
            WHERE s.City = ?
            AND c.ConnectorTypeID = ?
            AND s.Status = 'Active'
            AND c.Status IN ('Available', 'Charging')
        """

        rows = self.rows(query, city, connector_type_id)

        chargers = []

        for row in rows:
            charger = Charger(*row)
            chargers.append(charger)

        return chargers
