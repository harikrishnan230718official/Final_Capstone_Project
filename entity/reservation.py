class Reservation:

    def __init__(self,
                 reservation_id=None,
                 vehicle_id=None,
                 charger_id=None,
                 start_time=None,
                 end_time=None,
                 status="Requested",
                 created_at=None):

        self._reservation_id = reservation_id
        self._vehicle_id = vehicle_id
        self._charger_id = charger_id
        self._start_time = start_time
        self._end_time = end_time
        self._status = status
        self._created_at = created_at

    @property
    def reservation_id(self):
        return self._reservation_id

    @reservation_id.setter
    def reservation_id(self, value):
        self._reservation_id = value

    @property
    def vehicle_id(self):
        return self._vehicle_id

    @vehicle_id.setter
    def vehicle_id(self, value):
        self._vehicle_id = value

    @property
    def charger_id(self):
        return self._charger_id

    @charger_id.setter
    def charger_id(self, value):
        self._charger_id = value

    @property
    def start_time(self):
        return self._start_time

    @start_time.setter
    def start_time(self, value):
        self._start_time = value

    @property
    def end_time(self):
        return self._end_time

    @end_time.setter
    def end_time(self, value):
        self._end_time = value

    @property
    def status(self):
        return self._status

    @status.setter
    def status(self, value):
        self._status = value

    @property
    def created_at(self):
        return self._created_at

    @created_at.setter
    def created_at(self, value):
        self._created_at = value