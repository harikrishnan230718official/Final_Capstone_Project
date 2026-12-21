class EVChargingException(Exception):
    pass

class ReservationOverlapException(EVChargingException):
    pass

class IncompatibleConnectorException(EVChargingException):
    pass

class ChargerMaintenanceException(EVChargingException):
    pass

class InsufficientBalanceException(EVChargingException):
    pass

class RecordNotFoundException(EVChargingException):
    pass

class InvalidInputException(EVChargingException):
    pass
