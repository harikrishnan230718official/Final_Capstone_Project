from abc import ABC, abstractmethod

class IStationService(ABC):
    @abstractmethod
    def add_station(self, item):
        pass

    @abstractmethod
    def get_all_stations(self):
        pass

    @abstractmethod
    def update_station(self, item):
        pass

    @abstractmethod
    def remove_station(self, record_id):
        pass

    @abstractmethod
    def search_stations(self, city):
        pass

class IChargerService(ABC):
    @abstractmethod
    def add_charger(self, item):
        pass

    @abstractmethod
    def get_all_chargers(self):
        pass

    @abstractmethod
    def update_charger(self, item):
        pass

    @abstractmethod
    def remove_charger(self, record_id):
        pass

    @abstractmethod
    def search_chargers(self, city, connector_type_id):
        pass

class IDriverService(ABC):
    @abstractmethod
    def add_driver(self, item):
        pass

    @abstractmethod
    def get_all_drivers(self):
        pass

class IVehicleService(ABC):
    @abstractmethod
    def add_vehicle(self, item, connector_ids):
        pass

    @abstractmethod
    def get_all_vehicles(self):
        pass

class IReservationService(ABC):
    @abstractmethod
    def reserve(self, item):
        pass

    @abstractmethod
    def confirm(self, reservation_id):
        pass

    @abstractmethod
    def cancel(self, reservation_id):
        pass

class IChargingService(ABC):
    @abstractmethod
    def start(self, reservation_id):
        pass

    @abstractmethod
    def end(self, session_id, energy):
        pass

class IReportService(ABC):
    @abstractmethod
    def get_station_utilisation(self):
        pass

    @abstractmethod
    def get_revenue_per_city(self):
        pass

    @abstractmethod
    def get_driver_energy_ranking(self):
        pass

