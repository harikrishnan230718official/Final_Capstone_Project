
from datetime import datetime, date, timezone
from decimal import Decimal

from dao.station_service import StationService
from dao.charger_service import ChargerService
from dao.driver_service import DriverService
from dao.vehicle_service import VehicleService
from dao.reservation_service import ReservationService
from dao.charging_service import ChargingService
from dao.invoice_service import InvoiceService
from dao.report_service import ReportService
from dao.activity_log_service import ActivityLogService

from entity.station import Station
from entity.charger import Charger
from entity.driver import Driver
from entity.vehicle import Vehicle
from entity.reservation import Reservation

from util.db_connection import DBConnection
from util.mongo_connection import MongoConnection

from exception.custom_exceptions import EVChargingException


# Get input from user
def ask(message):
    return input(message + ": ").strip()


# Get integer input
def id_input(message="ID"):
    return int(ask(message))


# Get date and time input
def date_input(message):
    value = ask(message + " (YYYY-MM-DD HH:MM)")
    return datetime.strptime(value, "%Y-%m-%d %H:%M")


# Format values before displaying
def format_value(value):

    if isinstance(value, Decimal):
        return format(value, ".2f")

    if isinstance(value, datetime):
        return value.strftime("%Y-%m-%d %H:%M:%S")

    if isinstance(value, date):
        return value.strftime("%Y-%m-%d")

    if isinstance(value, dict):
        formatted_data = {}

        for key, val in value.items():
            formatted_data[key] = format_value(val)

        return formatted_data

    if isinstance(value, list):
        return [format_value(item) for item in value]

    return value


# Display records in structured format
def show(result):

    if result is None:
        print("\nNo records found")
        return

    if isinstance(result, list):

        if not result:
            print("\nNo records found")
            return

        for index, item in enumerate(result, 1):

            print("\n" + "=" * 45)
            print("RECORD", index)
            print("=" * 45)

            show(item)

    elif isinstance(result, dict):

        for key, value in result.items():

            label = key.replace("_", " ").title()

            print(label + " :", format_value(value))

    elif hasattr(result, "__dict__"):

        for key, value in vars(result).items():

            label = key.lstrip("_").replace("_", " ").title()

            print(label + " :", format_value(value))

    else:
        print(format_value(result))


# Get station details
def station_input(update=False):

    station_id = None

    if update:
        station_id = id_input("Station ID")

    name = ask("Station name")
    city = ask("City")
    address = ask("Address")
    status = ask("Status (Active/Inactive)") or "Active"

    return Station(
        station_id,
        name,
        city,
        address,
        status
    )


# Get charger details
def charger_input(update=False):

    charger_id = None

    if update:
        charger_id = id_input("Charger ID")

    station_id = id_input("Station ID")
    connector_id = id_input("Connector type ID")
    code = ask("Charger code")
    power = ask("Power rating in kW")
    tariff = ask("Tariff per kWh")
    status = ask("Status") or "Available"

    return Charger(
        charger_id,
        station_id,
        connector_id,
        code,
        power,
        tariff,
        status
    )


class MainModule:

    @staticmethod
    def main():

        try:

            # Create service objects
            station_service = StationService()
            charger_service = ChargerService()
            driver_service = DriverService()
            vehicle_service = VehicleService()
            reservation_service = ReservationService()
            charging_service = ChargingService()
            invoice_service = InvoiceService()
            report_service = ReportService()
            log_service = ActivityLogService()

            # Menu operations
            actions = [

                # Station operations
                ("Add station",
                 lambda: station_service.add_station(station_input())),

                ("Update station",
                 lambda: station_service.update_station(station_input(True))),

                ("Remove station",
                 lambda: station_service.remove_station(id_input("Station ID"))),

                ("List stations",
                 station_service.get_all_stations),

                ("Search stations by city",
                 lambda: station_service.search_stations(ask("City"))),

                # Charger operations
                ("Add charger",
                 lambda: charger_service.add_charger(charger_input())),

                ("Update charger",
                 lambda: charger_service.update_charger(charger_input(True))),

                ("Remove charger",
                 lambda: charger_service.remove_charger(id_input("Charger ID"))),

                ("List chargers",
                 charger_service.get_all_chargers),

                ("Search chargers",
                 lambda: charger_service.search_chargers(
                     ask("City"),
                     id_input("Connector type ID")
                 )),

                # Driver operations
                ("Register driver",
                 lambda: driver_service.add_driver(
                     Driver(
                         None,
                         ask("First name"),
                         ask("Last name"),
                         ask("Email"),
                         ask("Phone"),
                         ask("Wallet balance")
                     )
                 )),

                ("List drivers",
                 driver_service.get_all_drivers),

                ("Recharge wallet",
                 lambda: driver_service.recharge_wallet(
                     id_input("Driver ID"),
                     ask("Recharge amount")
                 )),

                # Vehicle operations
                ("Register vehicle",
                 lambda: vehicle_service.add_vehicle(
                     Vehicle(
                         None,
                         id_input("Driver ID"),
                         ask("Registration number"),
                         ask("Manufacturer"),
                         ask("Model"),
                         ask("Battery capacity in kWh")
                     ),
                     [
                         int(x.strip())
                         for x in ask(
                             "Connector IDs separated by comma"
                         ).split(",")
                     ]
                 )),

                ("List vehicles",
                 vehicle_service.get_all_vehicles),

                # Reservation operations
                ("Reserve charger",
                 lambda: reservation_service.reserve(
                     Reservation(
                         None,
                         id_input("Vehicle ID"),
                         id_input("Charger ID"),
                         date_input("Start time"),
                         date_input("End time")
                     )
                 )),

                ("Confirm reservation",
                 lambda: reservation_service.confirm(
                     id_input("Reservation ID")
                 )),

                ("Cancel reservation",
                 lambda: reservation_service.cancel(
                     id_input("Reservation ID")
                 )),

                ("List reservations",
                 reservation_service.get_all_reservations),

                # Charging operations
                ("Start charging",
                 lambda: charging_service.start(
                     id_input("Reservation ID")
                 )),

                ("End charging",
                 lambda: charging_service.end(
                     id_input("Session ID"),
                     ask("Energy delivered in kWh")
                 )),

                # Invoice operations
                ("List invoices",
                 invoice_service.get_all_invoices),

                # Reports
                ("R1 - Station utilisation",
                 report_service.get_station_utilisation),

                ("R2 - Revenue per city",
                 report_service.get_revenue_per_city),

                ("R3 - Driver energy ranking",
                 report_service.get_driver_energy_ranking),

                # MongoDB activity logs
                ("Search activity logs by record ID",
                 lambda: log_service.find_logs(
                     record_id=id_input("Record ID")
                 )),

                ("Search activity logs by date range",
                 lambda: log_service.find_logs(
                     start=date_input("Start UTC").replace(
                         tzinfo=timezone.utc
                     ),
                     end=date_input("End UTC").replace(
                         tzinfo=timezone.utc
                     )
                 )),

                ("Activity operation counts",
                 log_service.operation_counts),

                # Connector types
                ("List connector types",
                 lambda: station_service.rows(
                     "SELECT * FROM ConnectorType "
                     "ORDER BY ConnectorTypeID"
                 ))
            ]

            # Success messages for operations that modify data
            success_messages = {
                1: "Station added successfully!",
                2: "Station updated successfully!",
                3: "Station removed successfully!",
                6: "Charger added successfully!",
                7: "Charger updated successfully!",
                8: "Charger removed successfully!",
                11: "Driver registered successfully!",
                13: "Wallet recharged successfully!",
                14: "Vehicle registered successfully!",
                16: "Charger reserved successfully!",
                17: "Reservation confirmed successfully!",
                18: "Reservation cancelled successfully!",
                20: "Charging session started successfully!",
                21: "Charging session completed successfully!"
            }

            # Main menu loop
            while True:

                print("\n===================================")
                print("   SMART EV CHARGING NETWORK")
                print("===================================")

                for number, action in enumerate(actions, 1):
                    print(number, "-", action[0])

                print("0 - Exit")

                try:

                    choice = id_input("Enter your choice")

                    if choice == 0:
                        print("\nThank you for using the system!")
                        break

                    if choice < 1 or choice > len(actions):
                        print("\nInvalid menu choice")
                        continue

                    # Execute selected operation
                    result = actions[choice - 1][1]()

                    # Display success message after successful execution
                    if choice in success_messages:

                        print("\n" + "=" * 45)
                        print(success_messages[choice])
                        print("=" * 45)

                    # Display returned details
                    if result is not None:
                        show(result)

                except (
                    EVChargingException,
                    ValueError,
                    ArithmeticError
                ) as error:

                    print("\n" + "=" * 45)
                    print("OPERATION FAILED")
                    print("=" * 45)
                    print("Reason:", error)

                except Exception as error:

                    print("\n" + "=" * 45)
                    print("UNEXPECTED ERROR")
                    print("=" * 45)
                    print("Error type:", type(error).__name__)
                    print("Error details:", str(error))

        except (KeyboardInterrupt, EOFError):

            print("\nApplication closed")

        except Exception as error:

            print("\nStartup failed:")
            print(type(error).__name__, str(error))

        finally:

            # Close database connections
            DBConnection.close_connection()
            MongoConnection.close_connection()


if __name__ == "__main__":
    MainModule.main()
