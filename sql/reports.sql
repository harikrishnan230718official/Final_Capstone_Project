USE SmartEVChargingDB;
GO

-- R1: Station utilisation (previous 7 complete calendar days).
-- Installed capacity: all chargers, 24 hours/day, including maintenance.
CREATE OR ALTER VIEW dbo.vw_StationUtilisation AS
WITH Period AS (
    SELECT CAST(CAST(GETDATE() AS DATE) AS DATETIME2(0)) AS PeriodEnd,
           DATEADD(DAY, -7, CAST(CAST(GETDATE() AS DATE) AS DATETIME2(0))) AS PeriodStart
), UsagePerCharger AS (
    SELECT r.ChargerID,
           SUM(DATEDIFF_BIG(SECOND,
               CASE WHEN cs.ActualStartTime < p.PeriodStart THEN p.PeriodStart ELSE cs.ActualStartTime END,
               CASE WHEN cs.ActualEndTime > p.PeriodEnd THEN p.PeriodEnd ELSE cs.ActualEndTime END
           )) AS UsedSeconds
    FROM dbo.ChargingSession cs
    JOIN dbo.Reservation r ON cs.ReservationID = r.ReservationID
    CROSS JOIN Period p
    WHERE cs.Status = 'Completed'
      AND cs.ActualStartTime < p.PeriodEnd
      AND cs.ActualEndTime > p.PeriodStart
    GROUP BY r.ChargerID
)

SELECT s.StationID, s.StationName, s.City,
       COUNT(c.ChargerID) AS TotalChargers,
       CAST(COALESCE(SUM(u.UsedSeconds), 0) / 3600.0 AS DECIMAL(12,2)) AS UsedHours,
       COUNT(c.ChargerID) * 7 * 24 AS CapacityHours,
       CAST(COALESCE(SUM(u.UsedSeconds), 0) * 100.0 /
            NULLIF(COUNT(c.ChargerID) * 7 * 24 * 3600.0, 0) AS DECIMAL(10,2)) AS UtilisationPercentage
FROM dbo.Station s
LEFT JOIN dbo.Charger c ON s.StationID = c.StationID
LEFT JOIN UsagePerCharger u ON c.ChargerID = u.ChargerID
GROUP BY s.StationID, s.StationName, s.City;
GO

-- R2: All-time paid revenue per city.
CREATE OR ALTER VIEW dbo.vw_RevenuePerCity AS
SELECT s.City, COUNT(i.InvoiceID) AS PaidInvoices,
       CAST(COALESCE(SUM(i.Amount), 0) AS DECIMAL(18,2)) AS TotalRevenue
FROM dbo.Station s
LEFT JOIN dbo.Charger c ON s.StationID = c.StationID
LEFT JOIN dbo.Reservation r ON c.ChargerID = r.ChargerID
LEFT JOIN dbo.ChargingSession cs ON r.ReservationID = cs.ReservationID AND cs.Status = 'Completed'
LEFT JOIN dbo.Invoice i ON cs.SessionID = i.SessionID AND i.PaymentStatus = 'Paid'
GROUP BY s.City;
GO

-- R3: All-time driver ranking by completed charging energy.
CREATE OR ALTER VIEW dbo.vw_DriverEnergyRanking AS
SELECT d.DriverID, CONCAT(d.FirstName, ' ', d.LastName) AS DriverName,
       COUNT(cs.SessionID) AS TotalSessions,
       CAST(COALESCE(SUM(cs.EnergyDeliveredKWh), 0) AS DECIMAL(18,3)) AS TotalEnergyKWh,
       RANK() OVER (ORDER BY COALESCE(SUM(cs.EnergyDeliveredKWh), 0) DESC) AS EnergyRank
FROM dbo.Driver d
LEFT JOIN dbo.Vehicle v ON d.DriverID = v.DriverID
LEFT JOIN dbo.Reservation r ON v.VehicleID = r.VehicleID
LEFT JOIN dbo.ChargingSession cs ON r.ReservationID = cs.ReservationID AND cs.Status = 'Completed'
GROUP BY d.DriverID, d.FirstName, d.LastName;
GO

-- Execute reports
SELECT * FROM dbo.vw_StationUtilisation ORDER BY UtilisationPercentage DESC, StationID;
SELECT * FROM dbo.vw_RevenuePerCity ORDER BY TotalRevenue DESC, City;
SELECT * FROM dbo.vw_DriverEnergyRanking ORDER BY EnergyRank, DriverID;
GO
