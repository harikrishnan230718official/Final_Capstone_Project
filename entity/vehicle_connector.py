class VehicleConnector:

    def __init__(self,
                 vehicle_id=None,
                 connector_type_id=None):

        self._vehicle_id = vehicle_id
        self._connector_type_id = connector_type_id

    @property
    def vehicle_id(self):
        return self._vehicle_id

    @vehicle_id.setter
    def vehicle_id(self, value):
        self._vehicle_id = value

    @property
    def connector_type_id(self):
        return self._connector_type_id

    @connector_type_id.setter
    def connector_type_id(self, value):
        self._connector_type_id = value