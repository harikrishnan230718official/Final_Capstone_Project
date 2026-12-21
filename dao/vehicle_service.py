
from dao.base_service import *
from dao.interfaces import IVehicleService
from entity.vehicle import Vehicle


class VehicleService(BaseService, IVehicleService):

    def validate(self, item):
        item.driver_id = identifier(item.driver_id)
        item.registration_number = text(item.registration_number)
        item.manufacturer = text(item.manufacturer)
        item.model = text(item.model)
        item.battery_capacity_kwh = number(
            item.battery_capacity_kwh
        )

    def add_vehicle(self, item, connector_ids):

        # Validate vehicle details
        self.validate(item)

        # Remove duplicate connector IDs
        connector_ids = list(set(connector_ids))

        if not connector_ids:
            raise InvalidInputException(
                "At least one connector required"
            )

        with self.transaction() as c:

            # Check whether driver exists
            c.execute(
                "SELECT DriverID FROM Driver WHERE DriverID = ?",
                item.driver_id
            )

            driver = c.fetchone()

            if driver is None:
                raise RecordNotFoundException("Driver not found")

            # Insert vehicle
            c.execute(
                "INSERT INTO Vehicle "
                "(DriverID, RegistrationNumber, Manufacturer, "
                "Model, BatteryCapacityKWh) "
                "OUTPUT INSERTED.VehicleID "
                "VALUES (?, ?, ?, ?, ?)",
                item.driver_id,
                item.registration_number,
                item.manufacturer,
                item.model,
                item.battery_capacity_kwh
            )

            result = c.fetchone()
            vehicle_id = result[0]

            # Insert connector mappings
            for connector_id in connector_ids:

                connector_id = identifier(connector_id)

                c.execute(
                    "SELECT ConnectorTypeID FROM ConnectorType "
                    "WHERE ConnectorTypeID = ?",
                    connector_id
                )

                connector = c.fetchone()

                if connector is None:
                    raise RecordNotFoundException(
                        "Connector type not found: " + str(connector_id)
                    )

                c.execute(
                    "INSERT INTO VehicleConnector "
                    "(VehicleID, ConnectorTypeID) "
                    "VALUES (?, ?)",
                    vehicle_id,
                    connector_id
                )

        # Set generated vehicle ID
        item.vehicle_id = vehicle_id

        # Record activity in MongoDB
        self.log("ADD_VEHICLE", vehicle_id)

        return item

    def get_all_vehicles(self):

        query = "SELECT * FROM Vehicle ORDER BY VehicleID"

        result = self.rows(query)

        vehicles = []

        for row in result:
            vehicle = Vehicle(*row)
            vehicles.append(vehicle)

        return vehicles
