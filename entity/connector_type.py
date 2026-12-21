class ConnectorType:

    def __init__(self,
                 connector_type_id=None,
                 connector_name="",
                 current_type=""):

        self._connector_type_id = connector_type_id
        self._connector_name = connector_name
        self._current_type = current_type

    @property
    def connector_type_id(self):
        return self._connector_type_id

    @connector_type_id.setter
    def connector_type_id(self, value):
        self._connector_type_id = value

    @property
    def connector_name(self):
        return self._connector_name

    @connector_name.setter
    def connector_name(self, value):
        self._connector_name = value

    @property
    def current_type(self):
        return self._current_type

    @current_type.setter
    def current_type(self, value):
        self._current_type = value