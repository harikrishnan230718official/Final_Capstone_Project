from decimal import Decimal


class ChargingSession:

    def __init__(self,
                 session_id=None,
                 reservation_id=None,
                 actual_start_time=None,
                 actual_end_time=None,
                 energy_delivered_kwh=Decimal("0.000"),
                 applied_tariff_per_kwh=Decimal("0.00"),
                 status="InProgress"):

        self._session_id = session_id
        self._reservation_id = reservation_id
        self._actual_start_time = actual_start_time
        self._actual_end_time = actual_end_time

        self._energy_delivered_kwh = Decimal(
            str(energy_delivered_kwh)
        )

        self._applied_tariff_per_kwh = Decimal(
            str(applied_tariff_per_kwh)
        )

        self._status = status

    @property
    def session_id(self):
        return self._session_id

    @session_id.setter
    def session_id(self, value):
        self._session_id = value

    @property
    def reservation_id(self):
        return self._reservation_id

    @reservation_id.setter
    def reservation_id(self, value):
        self._reservation_id = value

    @property
    def actual_start_time(self):
        return self._actual_start_time

    @actual_start_time.setter
    def actual_start_time(self, value):
        self._actual_start_time = value

    @property
    def actual_end_time(self):
        return self._actual_end_time

    @actual_end_time.setter
    def actual_end_time(self, value):
        self._actual_end_time = value

    @property
    def energy_delivered_kwh(self):
        return self._energy_delivered_kwh

    @energy_delivered_kwh.setter
    def energy_delivered_kwh(self, value):
        self._energy_delivered_kwh = Decimal(str(value))

    @property
    def applied_tariff_per_kwh(self):
        return self._applied_tariff_per_kwh

    @applied_tariff_per_kwh.setter
    def applied_tariff_per_kwh(self, value):
        self._applied_tariff_per_kwh = Decimal(str(value))

    @property
    def status(self):
        return self._status

    @status.setter
    def status(self, value):
        self._status = value