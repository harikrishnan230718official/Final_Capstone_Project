
from datetime import datetime

from dao.base_service import *
from dao.interfaces import IReservationService
from entity.reservation import Reservation


def check_booking(status, compatible, overlap):

    if status == "Maintenance":
        raise ChargerMaintenanceException(
            "Charger is under maintenance"
        )

    if status not in ("Available", "Charging"):
        raise InvalidInputException("Charger is inactive")

    if not compatible:
        raise IncompatibleConnectorException(
            "Vehicle does not support this connector"
        )

    if overlap:
        raise ReservationOverlapException(
            "Charging slot overlaps another reservation"
        )


class ReservationService(BaseService, IReservationService):

    def reserve(self, item):

        # Validate reservation dates
        dates(item.start_time, item.end_time)

        now = datetime.now().replace(microsecond=0)

        if item.start_time < now:
            raise InvalidInputException(
                "Reservation must start in the future"
            )

        with self.transaction() as c:

            # Check charger
            c.execute(
                "SELECT ConnectorTypeID, Status, StationID "
                "FROM Charger WITH (UPDLOCK, HOLDLOCK) "
                "WHERE ChargerID = ?",
                identifier(item.charger_id)
            )

            charger = c.fetchone()

            if charger is None:
                raise RecordNotFoundException("Charger not found")

            connector_id = charger[0]
            charger_status = charger[1]
            station_id = charger[2]

            # Check station
            c.execute(
                "SELECT StationID FROM Station "
                "WHERE StationID = ? AND Status = 'Active'",
                station_id
            )

            station = c.fetchone()

            if station is None:
                raise InvalidInputException("Station is inactive")

            # Check vehicle
            c.execute(
                "SELECT DriverID FROM Vehicle WHERE VehicleID = ?",
                identifier(item.vehicle_id)
            )

            vehicle = c.fetchone()

            if vehicle is None:
                raise RecordNotFoundException("Vehicle not found")

            driver_id = vehicle[0]

            # Check connector compatibility
            c.execute(
                "SELECT 1 FROM VehicleConnector "
                "WHERE VehicleID = ? AND ConnectorTypeID = ?",
                item.vehicle_id,
                connector_id
            )

            compatible = c.fetchone()

            # Check reservation time overlap
            c.execute(
                "SELECT 1 FROM Reservation "
                "WHERE ChargerID = ? "
                "AND Status IN ('Requested', 'Confirmed') "
                "AND StartTime < ? AND EndTime > ?",
                item.charger_id,
                item.end_time,
                item.start_time
            )

            overlap = c.fetchone()

            # Apply booking rules
            check_booking(
                charger_status,
                compatible,
                overlap
            )

            # Insert reservation
            c.execute(
                "INSERT INTO Reservation "
                "(VehicleID, ChargerID, StartTime, EndTime) "
                "OUTPUT INSERTED.ReservationID, INSERTED.CreatedAt "
                "VALUES (?, ?, ?, ?)",
                item.vehicle_id,
                item.charger_id,
                item.start_time,
                item.end_time
            )

            result = c.fetchone()

            reservation_id = result[0]
            created_at = result[1]

        item.reservation_id = reservation_id
        item.created_at = created_at
        item.status = "Requested"

        self.log(
            "CREATE_RESERVATION",
            reservation_id,
            "Driver " + str(driver_id),
            charger_id=item.charger_id
        )

        return item

    def change(self, reservation_id, target):

        reservation_id = identifier(reservation_id)

        with self.transaction() as c:

            # Check reservation
            c.execute(
                "SELECT Status, ChargerID FROM Reservation "
                "WITH (UPDLOCK, HOLDLOCK) "
                "WHERE ReservationID = ?",
                reservation_id
            )

            reservation = c.fetchone()

            if reservation is None:
                raise RecordNotFoundException(
                    "Reservation not found"
                )

            current_status = reservation[0]
            charger_id = reservation[1]

            # Validate status transition
            if current_status not in ("Requested", "Confirmed"):
                raise InvalidInputException(
                    "Invalid reservation transition"
                )

            if target == "Confirmed" and current_status != "Requested":
                raise InvalidInputException(
                    "Only requested reservations can be confirmed"
                )

            # Check whether charging has started
            c.execute(
                "SELECT 1 FROM ChargingSession "
                "WHERE ReservationID = ?",
                reservation_id
            )

            session = c.fetchone()

            if session is not None:
                raise InvalidInputException(
                    "Charging has already started"
                )

            # Check charger before confirmation
            if target == "Confirmed":

                c.execute(
                    "SELECT Status FROM Charger WHERE ChargerID = ?",
                    charger_id
                )

                charger = c.fetchone()

                if charger is None:
                    raise RecordNotFoundException("Charger not found")

                if charger[0] == "Maintenance":
                    raise ChargerMaintenanceException(
                        "Charger is under maintenance"
                    )

            # Update reservation status
            c.execute(
                "UPDATE Reservation SET Status = ? "
                "WHERE ReservationID = ?",
                target,
                reservation_id
            )

        self.log(
            target.upper() + "_RESERVATION",
            reservation_id
        )

        return True

    def confirm(self, reservation_id):
        return self.change(reservation_id, "Confirmed")

    def cancel(self, reservation_id):
        return self.change(reservation_id, "Cancelled")

    def get_all_reservations(self):

        query = (
            "SELECT * FROM Reservation "
            "ORDER BY ReservationID"
        )

        result = self.rows(query)

        reservations = []

        for row in result:
            reservation = Reservation(*row)
            reservations.append(reservation)

        return reservations
