
from dao.base_service import *
from dao.interfaces import IStationService
from entity.station import Station


class StationService(BaseService, IStationService):

    def validate(self, item):
        item.station_name = text(item.station_name)
        item.city = text(item.city)
        item.address = text(item.address)
        item.status = text(item.status)

        if item.status not in ("Active", "Inactive"):
            raise InvalidInputException("Invalid station status")

    def add_station(self, item):
        self.validate(item)

        with self.transaction() as c:
            c.execute(
                "INSERT INTO Station "
                "(StationName, City, Address, Status) "
                "OUTPUT INSERTED.StationID "
                "VALUES (?, ?, ?, ?)",
                item.station_name,
                item.city,
                item.address,
                item.status
            )

            result = c.fetchone()
            record_id = result[0]

        item.station_id = record_id

        self.log("ADD_STATION", record_id)

        return item

    def get_all_stations(self):
        query = "SELECT * FROM Station ORDER BY StationID"

        result = self.rows(query)

        stations = []

        for row in result:
            station = Station(*row)
            stations.append(station)

        return stations

    def update_station(self, item):
        self.validate(item)
        record_id = identifier(item.station_id)

        with self.transaction() as c:

            # Check whether station exists
            c.execute(
                "SELECT StationID FROM Station "
                "WITH (UPDLOCK, HOLDLOCK) "
                "WHERE StationID = ?",
                record_id
            )

            result = c.fetchone()

            if result is None:
                raise RecordNotFoundException("Station not found")

            # Check for open reservations
            c.execute(
                "SELECT 1 FROM Reservation r "
                "JOIN Charger ch ON r.ChargerID = ch.ChargerID "
                "WHERE ch.StationID = ? "
                "AND r.Status IN ('Requested', 'Confirmed')",
                record_id
            )

            result = c.fetchone()

            if result is not None:
                raise InvalidInputException(
                    "Station has open reservations"
                )

            # Update station
            c.execute(
                "UPDATE Station "
                "SET StationName = ?, City = ?, Address = ?, Status = ? "
                "WHERE StationID = ?",
                item.station_name,
                item.city,
                item.address,
                item.status,
                record_id
            )

        self.log("UPDATE_STATION", record_id)

        return item

    def remove_station(self, record_id):
        record_id = identifier(record_id)

        with self.transaction() as c:

            # Check whether station exists
            c.execute(
                "SELECT StationID FROM Station "
                "WITH (UPDLOCK, HOLDLOCK) "
                "WHERE StationID = ?",
                record_id
            )

            result = c.fetchone()

            if result is None:
                raise RecordNotFoundException("Station not found")

            # Check for open reservations
            c.execute(
                "SELECT 1 FROM Reservation r "
                "JOIN Charger ch ON r.ChargerID = ch.ChargerID "
                "WHERE ch.StationID = ? "
                "AND r.Status IN ('Requested', 'Confirmed')",
                record_id
            )

            result = c.fetchone()

            if result is not None:
                raise InvalidInputException(
                    "Station has open reservations"
                )

            # Deactivate station instead of deleting it
            c.execute(
                "UPDATE Station SET Status = 'Inactive' "
                "WHERE StationID = ?",
                record_id
            )

        self.log("REMOVE_STATION", record_id)

        return True

    def search_stations(self, city):
        city = text(city)

        query = (
            "SELECT * FROM Station "
            "WHERE City = ? AND Status = 'Active'"
        )

        result = self.rows(query, city)

        stations = []

        for row in result:
            station = Station(*row)
            stations.append(station)

        return stations
