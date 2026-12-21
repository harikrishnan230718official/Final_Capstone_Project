
import unittest
from decimal import Decimal
from datetime import datetime, timedelta
from types import SimpleNamespace
from unittest.mock import MagicMock, patch

from dao.base_service import (
    BaseService,
    text,
    number,
    identifier,
    dates,
    required
)

from dao.reservation_service import (
    ReservationService,
    check_booking
)

from dao.charging_service import ChargingService

from dao.invoice_service import (
    calculate_amount,
    check_balance
)

from dao.report_service import ReportService

from exception.custom_exceptions import *

from entity.driver import Driver
from entity.station import Station


# --------------------------------------------------
# TEST 1: BUSINESS RULES
# --------------------------------------------------

class TestBusinessRules(unittest.TestCase):

    # BR1: Reservation overlap

    def test_overlap_allowed(self):
        # No existing reservation overlaps the selected time.
        check_booking("Available", True, False)

    def test_overlap_rejected(self):
        # Existing reservation overlaps the selected time.
        with self.assertRaises(ReservationOverlapException):
            check_booking("Available", True, True)

    # BR2: Connector compatibility

    def test_compatible_connector_allowed(self):
        # Vehicle supports the charger's connector.
        check_booking("Available", True, False)

    def test_incompatible_connector_rejected(self):
        # Vehicle does not support the charger's connector.
        with self.assertRaises(IncompatibleConnectorException):
            check_booking("Available", False, False)

    # BR3: Charger maintenance

    def test_available_charger_allowed(self):
        check_booking("Available", True, False)

    def test_maintenance_charger_rejected(self):
        with self.assertRaises(ChargerMaintenanceException):
            check_booking("Maintenance", True, False)

    def test_inactive_charger_rejected(self):
        with self.assertRaises(InvalidInputException):
            check_booking("Inactive", True, False)

    # BR4: Wallet balance

    def test_sufficient_wallet_balance_allowed(self):
        # Wallet balance is equal to the invoice amount.
        check_balance(
            Decimal("100.00"),
            Decimal("100.00")
        )

    def test_insufficient_wallet_balance_rejected(self):
        # Wallet balance is less than the invoice amount.
        with self.assertRaises(InsufficientBalanceException):
            check_balance(
                Decimal("99.00"),
                Decimal("100.00")
            )


# --------------------------------------------------
# TEST 2: INVOICE CALCULATIONS
# --------------------------------------------------

class TestInvoiceCalculation(unittest.TestCase):

    def test_invoice_calculation_first_value(self):
        # 15 kWh x Rs. 10 = Rs. 150
        result = calculate_amount("15", "10")

        self.assertEqual(
            result,
            Decimal("150.00")
        )

    def test_invoice_calculation_second_value(self):
        # 20 kWh x Rs. 12.50 = Rs. 250
        result = calculate_amount("20", "12.50")

        self.assertEqual(
            result,
            Decimal("250.00")
        )

    def test_invoice_rounding(self):
        # Check rounding to two decimal places.
        result = calculate_amount("1.005", "1")

        self.assertEqual(
            result,
            Decimal("1.01")
        )


# --------------------------------------------------
# TEST 3: INPUT VALIDATION
# --------------------------------------------------

class TestInputValidation(unittest.TestCase):

    def test_valid_text(self):
        result = text("  Chennai  ")

        self.assertEqual(result, "Chennai")

    def test_empty_text_rejected(self):
        with self.assertRaises(InvalidInputException):
            text("")

    def test_spaces_only_text_rejected(self):
        with self.assertRaises(InvalidInputException):
            text("   ")

    def test_negative_number_rejected(self):
        with self.assertRaises(InvalidInputException):
            number("-10")

    def test_nan_number_rejected(self):
        with self.assertRaises(InvalidInputException):
            number("NaN")

    def test_zero_number_rejected(self):
        with self.assertRaises(InvalidInputException):
            number("0")

    def test_valid_number(self):
        result = number("250.567")

        self.assertEqual(
            result,
            Decimal("250.57")
        )

    def test_zero_allowed_when_requested(self):
        result = number("0", zero=True)

        self.assertEqual(
            result,
            Decimal("0.00")
        )

    def test_valid_identifier(self):
        self.assertEqual(identifier(10), 10)

    def test_zero_identifier_rejected(self):
        with self.assertRaises(InvalidInputException):
            identifier(0)

    def test_negative_identifier_rejected(self):
        with self.assertRaises(InvalidInputException):
            identifier(-5)

    def test_boolean_identifier_rejected(self):
        with self.assertRaises(InvalidInputException):
            identifier(True)

    def test_valid_dates(self):
        start = datetime.now()
        end = start + timedelta(hours=2)

        dates(start, end)

    def test_equal_dates_rejected(self):
        start = datetime.now()

        with self.assertRaises(InvalidInputException):
            dates(start, start)

    def test_end_before_start_rejected(self):
        start = datetime.now()
        end = start - timedelta(hours=1)

        with self.assertRaises(InvalidInputException):
            dates(start, end)


# --------------------------------------------------
# TEST 4: RESERVATION SERVICE
# --------------------------------------------------

class TestReservationService(unittest.TestCase):

    def setUp(self):
        # Create a fake SQL connection.
        self.connection = MagicMock()

        # Create a fake MongoDB activity logger.
        self.logger = MagicMock()

        self.service = ReservationService(
            self.connection,
            self.logger
        )

    def test_reservation_created_successfully(self):
        # Prepare future reservation dates.
        start = datetime.now() + timedelta(hours=1)
        end = start + timedelta(hours=2)

        # Provide the responses expected from SQL queries:
        # 1. Charger found and available.
        # 2. Station is active.
        # 3. Vehicle found.
        # 4. Connector is compatible.
        # 5. No overlapping reservation.
        # 6. New reservation ID and creation date.
        created_at = datetime.now()

        cursor = self.connection.cursor.return_value

        cursor.fetchone.side_effect = [
            (1, "Available", 10),
            (10,),
            (5,),
            (1,),
            None,
            (101, created_at)
        ]

        reservation = SimpleNamespace(
            vehicle_id=5,
            charger_id=20,
            start_time=start,
            end_time=end
        )

        result = self.service.reserve(reservation)

        self.assertEqual(result.reservation_id, 101)
        self.assertEqual(result.status, "Requested")
        self.assertEqual(result.created_at, created_at)

        self.connection.commit.assert_called_once()

    def test_reservation_rejected_when_charger_missing(self):
        start = datetime.now() + timedelta(hours=1)
        end = start + timedelta(hours=2)

        cursor = self.connection.cursor.return_value
        cursor.fetchone.return_value = None

        reservation = SimpleNamespace(
            vehicle_id=5,
            charger_id=999,
            start_time=start,
            end_time=end
        )

        with self.assertRaises(RecordNotFoundException):
            self.service.reserve(reservation)

        self.connection.rollback.assert_called_once()

    def test_past_reservation_rejected(self):
        start = datetime.now() - timedelta(hours=2)
        end = datetime.now() - timedelta(hours=1)

        reservation = SimpleNamespace(
            vehicle_id=5,
            charger_id=20,
            start_time=start,
            end_time=end
        )

        with self.assertRaises(InvalidInputException):
            self.service.reserve(reservation)

    def test_confirmation_successful(self):
        cursor = self.connection.cursor.return_value

        # Reservation is Requested.
        # No charging session exists.
        # Charger is Available.
        cursor.fetchone.side_effect = [
            ("Requested", 20),
            None,
            ("Available",)
        ]

        result = self.service.confirm(101)

        self.assertTrue(result)
        self.connection.commit.assert_called_once()

    def test_cancellation_successful(self):
        cursor = self.connection.cursor.return_value

        # Reservation is Confirmed.
        # No charging session exists.
        cursor.fetchone.side_effect = [
            ("Confirmed", 20),
            None
        ]

        result = self.service.cancel(101)

        self.assertTrue(result)
        self.connection.commit.assert_called_once()

    def test_missing_reservation_rejected(self):
        cursor = self.connection.cursor.return_value
        cursor.fetchone.return_value = None

        with self.assertRaises(RecordNotFoundException):
            self.service.confirm(999)

        self.connection.rollback.assert_called_once()


# --------------------------------------------------
# TEST 5: CHARGING SERVICE
# --------------------------------------------------

class TestChargingService(unittest.TestCase):

    def setUp(self):
        self.connection = MagicMock()
        self.logger = MagicMock()

        self.service = ChargingService(
            self.connection,
            self.logger
        )

    def test_start_charging_successfully(self):
        # Make a reservation that is currently active.
        start = datetime.now() - timedelta(minutes=10)
        end = datetime.now() + timedelta(hours=1)

        cursor = self.connection.cursor.return_value

        # SQL responses:
        # 1. Reservation is Confirmed and within its time slot.
        # 2. Charger is Available with tariff Rs. 10.
        # 3. No existing charging session.
        # 4. Newly created charging session.
        cursor.fetchone.side_effect = [
            (20, "Confirmed", start, end),
            ("Available", Decimal("10.00")),
            None,
            (501, 101, datetime.now(), None, None,
             Decimal("10.00"), "InProgress")
        ]

        fake_session = MagicMock()

        with patch(
            "dao.charging_service.ChargingSession",
            return_value=fake_session
        ):
            result = self.service.start(101)

        self.assertEqual(result, fake_session)
        self.connection.commit.assert_called_once()

    def test_start_rejected_for_unconfirmed_reservation(self):
        start = datetime.now() - timedelta(minutes=10)
        end = datetime.now() + timedelta(hours=1)

        cursor = self.connection.cursor.return_value

        cursor.fetchone.return_value = (
            20,
            "Requested",
            start,
            end
        )

        with self.assertRaises(InvalidInputException):
            self.service.start(101)

        self.connection.rollback.assert_called_once()

    def test_start_rejected_for_maintenance_charger(self):
        start = datetime.now() - timedelta(minutes=10)
        end = datetime.now() + timedelta(hours=1)

        cursor = self.connection.cursor.return_value

        cursor.fetchone.side_effect = [
            (20, "Confirmed", start, end),
            ("Maintenance", Decimal("10.00"))
        ]

        with self.assertRaises(ChargerMaintenanceException):
            self.service.start(101)

        self.connection.rollback.assert_called_once()

    def test_end_charging_successfully(self):
        start_time = datetime.now() - timedelta(minutes=10)

        cursor = self.connection.cursor.return_value

        # SQL responses:
        # 1. Charging session is InProgress.
        # 2. Reservation and driver are found.
        # 3. Driver has sufficient wallet balance.
        # 4. Invoice is created.
        cursor.fetchone.side_effect = [
            (
                101,
                start_time,
                Decimal("10.00"),
                "InProgress"
            ),
            (20, 5),
            (Decimal("100.00"),),
            (701, 501, Decimal("50.00"), datetime.now(),
             "Paid", datetime.now())
        ]

        fake_invoice = MagicMock()

        with patch(
            "dao.charging_service.Invoice",
            return_value=fake_invoice
        ):
            result = self.service.end(501, 5)

        self.assertEqual(result, fake_invoice)
        self.connection.commit.assert_called_once()

    def test_end_charging_rejected_for_insufficient_balance(self):
        start_time = datetime.now() - timedelta(minutes=10)

        cursor = self.connection.cursor.return_value

        # 5 kWh x Rs. 10 = Rs. 50.
        # Driver has only Rs. 20.
        cursor.fetchone.side_effect = [
            (
                101,
                start_time,
                Decimal("10.00"),
                "InProgress"
            ),
            (20, 5),
            (Decimal("20.00"),)
        ]

        with self.assertRaises(InsufficientBalanceException):
            self.service.end(501, 5)

        # Transaction must roll back.
        self.connection.rollback.assert_called_once()

    def test_end_missing_session_rejected(self):
        cursor = self.connection.cursor.return_value
        cursor.fetchone.return_value = None

        with self.assertRaises(RecordNotFoundException):
            self.service.end(999, 5)

        self.connection.rollback.assert_called_once()

    def test_end_completed_session_rejected(self):
        start_time = datetime.now() - timedelta(minutes=10)

        cursor = self.connection.cursor.return_value

        cursor.fetchone.return_value = (
            101,
            start_time,
            Decimal("10.00"),
            "Completed"
        )

        with self.assertRaises(InvalidInputException):
            self.service.end(501, 5)

        self.connection.rollback.assert_called_once()


# --------------------------------------------------
# TEST 6: ENTITY CLASSES
# --------------------------------------------------

class TestEntities(unittest.TestCase):

    def test_driver_decimal_value(self):
        driver = Driver(wallet_balance="100.50")

        self.assertEqual(
            driver.wallet_balance,
            Decimal("100.50")
        )

    def test_station_property(self):
        station = Station()

        station.city = "Chennai"

        self.assertEqual(
            station.city,
            "Chennai"
        )


# --------------------------------------------------
# TEST 7: DATABASE TRANSACTION
# --------------------------------------------------

class TestDatabaseTransaction(unittest.TestCase):

    def test_transaction_commit(self):
        connection = MagicMock()
        logger = MagicMock()

        service = BaseService(connection, logger)

        with service.transaction():
            pass

        connection.commit.assert_called_once()

    def test_transaction_rollback(self):
        connection = MagicMock()
        logger = MagicMock()

        service = BaseService(connection, logger)

        with self.assertRaises(ValueError):
            with service.transaction():
                raise ValueError("Test error")

        connection.rollback.assert_called_once()

    def test_record_not_found(self):
        cursor = MagicMock()

        cursor.fetchone.return_value = None

        with self.assertRaises(RecordNotFoundException):
            required(cursor, "SELECT 1")


# --------------------------------------------------
# TEST 8: REPORT QUERIES
# --------------------------------------------------

class TestReportQueries(unittest.TestCase):

    def setUp(self):
        self.connection = MagicMock()
        self.service = ReportService(self.connection)

    def test_station_utilisation_report_query(self):
        self.service.get_station_utilisation()

        query = (
            self.connection.cursor.return_value
            .execute.call_args.args[0]
        )

        self.assertIn(
            "vw_StationUtilisation",
            query
        )

    def test_revenue_per_city_report_query(self):
        self.service.get_revenue_per_city()

        query = (
            self.connection.cursor.return_value
            .execute.call_args.args[0]
        )

        self.assertIn(
            "vw_RevenuePerCity",
            query
        )

    def test_driver_energy_ranking_report_query(self):
        self.service.get_driver_energy_ranking()

        query = (
            self.connection.cursor.return_value
            .execute.call_args.args[0]
        )

        self.assertIn(
            "vw_DriverEnergyRanking",
            query
        )


# --------------------------------------------------
# RUN ALL TESTS
# --------------------------------------------------

if __name__ == "__main__":
    unittest.main()
