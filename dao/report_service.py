from dao.base_service import BaseService
from dao.interfaces import IReportService

class ReportService(BaseService, IReportService):
    def get_station_utilisation(self):
        return self.rows('SELECT * FROM dbo.vw_StationUtilisation ORDER BY UtilisationPercentage DESC, StationID')

    def get_revenue_per_city(self):
        return self.rows('SELECT * FROM dbo.vw_RevenuePerCity ORDER BY TotalRevenue DESC, City')

    def get_driver_energy_ranking(self):
        return self.rows('SELECT * FROM dbo.vw_DriverEnergyRanking ORDER BY EnergyRank, DriverID')
