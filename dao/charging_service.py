
from dao.base_service import *
from dao.interfaces import IChargingService
from dao.invoice_service import calculate_amount, check_balance
from entity.charging_session import ChargingSession
from entity.invoice import Invoice


class ChargingService(BaseService, IChargingService):

    # Start charging session
    def start(self, reservation_id):

        reservation_id = identifier(reservation_id)

        now = datetime.now().replace(microsecond=0)

        with self.transaction() as cursor:

            # Check reservation
            cursor.execute(
                """
                SELECT ChargerID, Status, StartTime, EndTime
                FROM Reservation WITH (UPDLOCK, HOLDLOCK)
                WHERE ReservationID=?
                """,
                reservation_id
            )

            reservation = cursor.fetchone()

            if reservation is None:
                raise RecordNotFoundException("Reservation not found")

            # Check reservation status and time
            if reservation[1] != "Confirmed":
                raise InvalidInputException(
                    "Reservation must be confirmed"
                )

            if not reservation[2] <= now < reservation[3]:
                raise InvalidInputException(
                    "Current time is outside the booked slot"
                )

            # Check charger
            cursor.execute(
                """
                SELECT Status, TariffPerKWh
                FROM Charger WITH (UPDLOCK, HOLDLOCK)
                WHERE ChargerID=?
                """,
                reservation[0]
            )

            charger = cursor.fetchone()

            if charger is None:
                raise RecordNotFoundException("Charger not found")

            if charger[0] == "Maintenance":
                raise ChargerMaintenanceException(
                    "Charger is under maintenance"
                )

            if charger[0] != "Available":
                raise InvalidInputException(
                    "Charger is not available"
                )

            # Check whether session already exists
            cursor.execute(
                """
                SELECT 1 FROM ChargingSession
                WHERE ReservationID=?
                """,
                reservation_id
            )

            result = cursor.fetchone()

            if result is not None:
                raise InvalidInputException(
                    "Charging session already exists"
                )

            # Create charging session
            query = """
                INSERT INTO ChargingSession
                (ReservationID, ActualStartTime, AppliedTariffPerKWh)
                OUTPUT INSERTED.*
                VALUES (?, ?, ?)
            """

            cursor.execute(
                query,
                reservation_id,
                now,
                charger[1]
            )

            row = cursor.fetchone()

            # Change charger status
            cursor.execute(
                """
                UPDATE Charger
                SET Status='Charging'
                WHERE ChargerID=?
                """,
                reservation[0]
            )

        session = ChargingSession(*row)

        self.log(
            "START_CHARGING",
            session.session_id,
            reservation_id=reservation_id
        )

        return session

    # End charging session
    def end(self, session_id, energy):

        session_id = identifier(session_id)

        energy = number(energy, zero=True, places=3)

        now = datetime.now().replace(microsecond=0)

        with self.transaction() as cursor:

            # Check charging session
            cursor.execute(
                """
                SELECT ReservationID, ActualStartTime,
                       AppliedTariffPerKWh, Status
                FROM ChargingSession WITH (UPDLOCK, HOLDLOCK)
                WHERE SessionID=?
                """,
                session_id
            )

            session = cursor.fetchone()

            if session is None:
                raise RecordNotFoundException(
                    "Charging session not found"
                )

            # Check session status
            if session[3] != "InProgress":
                raise InvalidInputException(
                    "Session is not in progress"
                )

            if now <= session[1]:
                raise InvalidInputException(
                    "Charging duration must be positive"
                )

            # Get charger and driver details
            cursor.execute(
                """
                SELECT r.ChargerID, v.DriverID
                FROM Reservation r
                JOIN Vehicle v
                    ON r.VehicleID = v.VehicleID
                WHERE r.ReservationID=?
                """,
                session[0]
            )

            reservation = cursor.fetchone()

            if reservation is None:
                raise RecordNotFoundException(
                    "Reservation or vehicle not found"
                )

            charger_id = reservation[0]
            driver_id = reservation[1]

            # Get driver wallet balance
            cursor.execute(
                """
                SELECT WalletBalance
                FROM Driver WITH (UPDLOCK, HOLDLOCK)
                WHERE DriverID=?
                """,
                driver_id
            )

            driver = cursor.fetchone()

            if driver is None:
                raise RecordNotFoundException("Driver not found")

            wallet_balance = driver[0]

            # Calculate invoice amount
            amount = calculate_amount(
                energy,
                session[2]
            )

            # Check wallet balance
            check_balance(wallet_balance, amount)

            # Deduct amount from wallet
            cursor.execute(
                """
                UPDATE Driver
                SET WalletBalance = WalletBalance - ?
                WHERE DriverID=?
                """,
                amount,
                driver_id
            )

            # Update charging session
            cursor.execute(
                """
                UPDATE ChargingSession
                SET ActualEndTime=?,
                    EnergyDeliveredKWh=?,
                    Status='Completed'
                WHERE SessionID=?
                """,
                now,
                energy,
                session_id
            )

            # Generate invoice
            query = """
                INSERT INTO Invoice
                (SessionID, Amount, InvoiceDate, PaymentStatus, PaidAt)
                OUTPUT INSERTED.*
                VALUES (?, ?, ?, 'Paid', ?)
            """

            cursor.execute(
                query,
                session_id,
                amount,
                now,
                now
            )

            row = cursor.fetchone()

            # Complete reservation
            cursor.execute(
                """
                UPDATE Reservation
                SET Status='Completed'
                WHERE ReservationID=?
                """,
                session[0]
            )

            # Make charger available
            cursor.execute(
                """
                UPDATE Charger
                SET Status='Available'
                WHERE ChargerID=?
                """,
                charger_id
            )

        invoice = Invoice(*row)

        # Save activity log
        self.log(
            "END_CHARGING",
            session_id,
            "Driver " + str(driver_id),
            invoice_id=invoice.invoice_id,
            amount=str(amount),
            energy=str(energy)
        )

        return invoice
