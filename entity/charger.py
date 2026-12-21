from decimal import Decimal


class Charger:

    def __init__(self,
                 charger_id=None,
                 station_id=None,
                 connector_type_id=None,
                 charger_code="",
                 power_rating_kw=Decimal("0.00"),
                 tariff_per_kwh=Decimal("0.00"),
                 status="Available"):

        self._charger_id = charger_id
        self._station_id = station_id
        self._connector_type_id = connector_type_id
        self._charger_code = charger_code
        self._power_rating_kw = Decimal(str(power_rating_kw))
        self._tariff_per_kwh = Decimal(str(tariff_per_kwh))
        self._status = status

    @property
    def charger_id(self):
        return self._charger_id

    @charger_id.setter
    def charger_id(self, value):
        self._charger_id = value

    @property
    def station_id(self):
        return self._station_id

    @station_id.setter
    def station_id(self, value):
        self._station_id = value

    @property
    def connector_type_id(self):
        return self._connector_type_id

    @connector_type_id.setter
    def connector_type_id(self, value):
        self._connector_type_id = value

    @property
    def charger_code(self):
        return self._charger_code

    @charger_code.setter
    def charger_code(self, value):
        self._charger_code = value

    @property
    def power_rating_kw(self):
        return self._power_rating_kw

    @power_rating_kw.setter
    def power_rating_kw(self, value):
        self._power_rating_kw = Decimal(str(value))

    @property
    def tariff_per_kwh(self):
        return self._tariff_per_kwh

    @tariff_per_kwh.setter
    def tariff_per_kwh(self, value):
        self._tariff_per_kwh = Decimal(str(value))

    @property
    def status(self):
        return self._status

    @status.setter
    def status(self, value):
        self._status = value