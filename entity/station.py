class Station:

    def __init__(self,
                 station_id=None,
                 station_name="",
                 city="",
                 address="",
                 status="Active"):

        self._station_id = station_id
        self._station_name = station_name
        self._city = city
        self._address = address
        self._status = status

    @property
    def station_id(self):
        return self._station_id

    @station_id.setter
    def station_id(self, value):
        self._station_id = value

    @property
    def station_name(self):
        return self._station_name

    @station_name.setter
    def station_name(self, value):
        self._station_name = value

    @property
    def city(self):
        return self._city

    @city.setter
    def city(self, value):
        self._city = value

    @property
    def address(self):
        return self._address

    @address.setter
    def address(self, value):
        self._address = value

    @property
    def status(self):
        return self._status

    @status.setter
    def status(self, value):
        self._status = value