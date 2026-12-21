from decimal import Decimal


class Vehicle:

    def __init__(self,
                 vehicle_id=None,
                 driver_id=None,
                 registration_number="",
                 manufacturer="",
                 model="",
                 battery_capacity_kwh=Decimal("0.00")):

        self._vehicle_id = vehicle_id
        self._driver_id = driver_id
        self._registration_number = registration_number
        self._manufacturer = manufacturer
        self._model = model
        self._battery_capacity_kwh = Decimal(
            str(battery_capacity_kwh)
        )

    @property
    def vehicle_id(self):
        return self._vehicle_id

    @vehicle_id.setter
    def vehicle_id(self, value):
        self._vehicle_id = value

    @property
    def driver_id(self):
        return self._driver_id

    @driver_id.setter
    def driver_id(self, value):
        self._driver_id = value

    @property
    def registration_number(self):
        return self._registration_number

    @registration_number.setter
    def registration_number(self, value):
        self._registration_number = value

    @property
    def manufacturer(self):
        return self._manufacturer

    @manufacturer.setter
    def manufacturer(self, value):
        self._manufacturer = value

    @property
    def model(self):
        return self._model

    @model.setter
    def model(self, value):
        self._model = value

    @property
    def battery_capacity_kwh(self):
        return self._battery_capacity_kwh

    @battery_capacity_kwh.setter
    def battery_capacity_kwh(self, value):
        self._battery_capacity_kwh = Decimal(str(value))