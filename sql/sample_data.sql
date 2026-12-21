USE SmartEVChargingDB;
GO
SET XACT_ABORT ON;
BEGIN TRANSACTION;

IF EXISTS (SELECT 1 FROM Station) OR EXISTS (SELECT 1 FROM ConnectorType)
OR EXISTS (SELECT 1 FROM Charger) OR EXISTS (SELECT 1 FROM Driver)
OR EXISTS (SELECT 1 FROM Vehicle) OR EXISTS (SELECT 1 FROM VehicleConnector)
OR EXISTS (SELECT 1 FROM Reservation) OR EXISTS (SELECT 1 FROM ChargingSession)
OR EXISTS (SELECT 1 FROM Invoice)
BEGIN
    ROLLBACK TRANSACTION;
    THROW 50001, 'Sample data requires empty tables.', 1;
END;

SET IDENTITY_INSERT dbo.Station ON;
INSERT INTO dbo.Station (StationID, StationName, City, Address) VALUES
(1, 'GreenCharge Hub','Chennai','OMR, Sholinganallur'),
(2, 'EV Power Station','Coimbatore','Avinashi Road'),
(3, 'EcoCharge Point','Salem','Five Roads'),
(4, 'SmartCharge Plaza','Madurai','KK Nagar'),
(5, 'Highway EV Hub','Namakkal','Salem Road');
SET IDENTITY_INSERT dbo.Station OFF;

SET IDENTITY_INSERT dbo.ConnectorType ON;
INSERT INTO dbo.ConnectorType (ConnectorTypeID, ConnectorName, CurrentType) VALUES
(1, 'Type 1','AC'),
(2, 'Type 2','AC'),
(3, 'CCS1','DC'),
(4, 'CCS2','DC'),
(5, 'CHAdeMO','DC');
SET IDENTITY_INSERT dbo.ConnectorType OFF;

SET IDENTITY_INSERT dbo.Charger ON;
INSERT INTO dbo.Charger (ChargerID, StationID, ConnectorTypeID, ChargerCode, PowerRatingKW, TariffPerKWh, Status) VALUES
(1, 1, 2, 'CHN01',22,10,'Available'),
(2, 1, 4, 'CHN02',60,15,'Available'),
(3, 2, 2, 'CBE01',22,11,'Available'),
(4, 2, 4, 'CBE02',60,14,'Available'),
(5, 3, 2, 'SLM01',22,10,'Available'),
(6, 3, 4, 'SLM02',50,13,'Maintenance'),
(7, 4, 2, 'MDU01',22,11,'Available'),
(8, 4, 4, 'MDU02',60,15,'Available'),
(9, 5, 2, 'NMK01',22,9,'Available'),
(10, 5, 4, 'NMK02',50,12,'Available');
SET IDENTITY_INSERT dbo.Charger OFF;

SET IDENTITY_INSERT dbo.Driver ON;
INSERT INTO dbo.Driver (DriverID, FirstName, LastName, Email, Phone, WalletBalance, RegisteredDate) VALUES
(1, 'Arun','Kumar','arun@example.com','9000000001',1610,'2026-11-01'),
(2, 'Priya','Raman','priya@example.com','9000000002',1795,'2026-11-01'),
(3, 'Karthik','Raj','karthik@example.com','9000000003',1398,'2026-11-01'),
(4, 'Divya','Devi','divya@example.com','9000000004',2090,'2026-11-01'),
(5, 'Vijay','Anand','vijay@example.com','9000000005',1732,'2026-11-01'),
(6, 'Meena','Ravi','meena@example.com','9000000006',1280,'2026-11-01'),
(7, 'Suresh','Babu','suresh@example.com','9000000007',1912,'2026-11-01'),
(8, 'Anitha','Mani','anitha@example.com','9000000008',1646,'2026-11-01'),
(9, 'Rahul','Dev','rahul@example.com','9000000009',2356,'2026-11-01'),
(10, 'Nisha','Sri','nisha@example.com','9000000010',50,'2026-11-01');
SET IDENTITY_INSERT dbo.Driver OFF;

SET IDENTITY_INSERT dbo.Vehicle ON;
INSERT INTO dbo.Vehicle (VehicleID, DriverID, RegistrationNumber, Manufacturer, Model, BatteryCapacityKWh) VALUES
(1, 1, 'TN01EV1001','Tata','Nexon EV',40.5),
(2, 2, 'TN02EV1002','MG','ZS EV',50.3),
(3, 3, 'TN37EV1003','Tata','Punch EV',35.0),
(4, 4, 'TN38EV1004','Hyundai','Ioniq 5',72.6),
(5, 5, 'TN30EV1005','Mahindra','XUV400',39.4),
(6, 6, 'TN31EV1006','Tata','Tiago EV',24.0),
(7, 7, 'TN58EV1007','MG','Comet EV',17.3),
(8, 8, 'TN59EV1008','Tata','Tigor EV',26.0),
(9, 9, 'TN28EV1009','Citroen','eC3',29.2),
(10, 10, 'TN88EV1010','MG','Comet EV',17.3);
SET IDENTITY_INSERT dbo.Vehicle OFF;

INSERT INTO dbo.VehicleConnector (VehicleID, ConnectorTypeID) VALUES
(1, 2),
(2, 2),
(3, 2),
(4, 2),
(5, 2),
(6, 2),
(7, 2),
(8, 2),
(9, 2),
(10, 2),
(1, 4),
(2, 4),
(3, 4),
(4, 4),
(5, 4);

DECLARE @Today DATETIME2(0) = CAST(CAST(GETDATE() AS DATE) AS DATETIME2(0));

SET IDENTITY_INSERT dbo.Reservation ON;
INSERT INTO dbo.Reservation (ReservationID, VehicleID, ChargerID, StartTime, EndTime, Status, CreatedAt) VALUES
(1, 1, 1, DATEADD(HOUR, 9, DATEADD(DAY, -3, @Today)), DATEADD(HOUR, 10, DATEADD(DAY, -3, @Today)), 'Completed', DATEADD(DAY, -1, DATEADD(HOUR, 9, DATEADD(DAY, -3, @Today)))),
(2, 2, 2, DATEADD(HOUR, 9, DATEADD(DAY, -3, @Today)), DATEADD(HOUR, 10, DATEADD(DAY, -3, @Today)), 'Completed', DATEADD(DAY, -1, DATEADD(HOUR, 9, DATEADD(DAY, -3, @Today)))),
(3, 3, 3, DATEADD(HOUR, 10, DATEADD(DAY, -3, @Today)), DATEADD(HOUR, 11, DATEADD(DAY, -3, @Today)), 'Completed', DATEADD(DAY, -1, DATEADD(HOUR, 10, DATEADD(DAY, -3, @Today)))),
(4, 4, 4, DATEADD(HOUR, 10, DATEADD(DAY, -3, @Today)), DATEADD(HOUR, 11, DATEADD(DAY, -3, @Today)), 'Completed', DATEADD(DAY, -1, DATEADD(HOUR, 10, DATEADD(DAY, -3, @Today)))),
(5, 5, 5, DATEADD(HOUR, 11, DATEADD(DAY, -3, @Today)), DATEADD(HOUR, 12, DATEADD(DAY, -3, @Today)), 'Completed', DATEADD(DAY, -1, DATEADD(HOUR, 11, DATEADD(DAY, -3, @Today)))),
(6, 6, 5, DATEADD(HOUR, 12, DATEADD(DAY, -3, @Today)), DATEADD(HOUR, 13, DATEADD(DAY, -3, @Today)), 'Completed', DATEADD(DAY, -1, DATEADD(HOUR, 12, DATEADD(DAY, -3, @Today)))),
(7, 7, 7, DATEADD(HOUR, 9, DATEADD(DAY, -3, @Today)), DATEADD(HOUR, 10, DATEADD(DAY, -3, @Today)), 'Completed', DATEADD(DAY, -1, DATEADD(HOUR, 9, DATEADD(DAY, -3, @Today)))),
(8, 8, 7, DATEADD(HOUR, 10, DATEADD(DAY, -3, @Today)), DATEADD(HOUR, 11, DATEADD(DAY, -3, @Today)), 'Completed', DATEADD(DAY, -1, DATEADD(HOUR, 10, DATEADD(DAY, -3, @Today)))),
(9, 9, 9, DATEADD(HOUR, 9, DATEADD(DAY, -3, @Today)), DATEADD(HOUR, 10, DATEADD(DAY, -3, @Today)), 'Completed', DATEADD(DAY, -1, DATEADD(HOUR, 9, DATEADD(DAY, -3, @Today)))),
(10, 1, 10, DATEADD(HOUR, 9, DATEADD(DAY, -2, @Today)), DATEADD(HOUR, 10, DATEADD(DAY, -2, @Today)), 'Completed', DATEADD(DAY, -1, DATEADD(HOUR, 9, DATEADD(DAY, -2, @Today)))),
(11, 2, 8, DATEADD(HOUR, 10, DATEADD(DAY, -2, @Today)), DATEADD(HOUR, 11, DATEADD(DAY, -2, @Today)), 'Completed', DATEADD(DAY, -1, DATEADD(HOUR, 10, DATEADD(DAY, -2, @Today)))),
(12, 3, 2, DATEADD(HOUR, 11, DATEADD(DAY, -2, @Today)), DATEADD(HOUR, 12, DATEADD(DAY, -2, @Today)), 'Completed', DATEADD(DAY, -1, DATEADD(HOUR, 11, DATEADD(DAY, -2, @Today)))),
(13, 4, 4, DATEADD(HOUR, 12, DATEADD(DAY, -2, @Today)), DATEADD(HOUR, 13, DATEADD(DAY, -2, @Today)), 'Completed', DATEADD(DAY, -1, DATEADD(HOUR, 12, DATEADD(DAY, -2, @Today)))),
(14, 5, 10, DATEADD(HOUR, 13, DATEADD(DAY, -2, @Today)), DATEADD(HOUR, 14, DATEADD(DAY, -2, @Today)), 'Completed', DATEADD(DAY, -1, DATEADD(HOUR, 13, DATEADD(DAY, -2, @Today)))),
(15, 6, 5, DATEADD(HOUR, 14, DATEADD(DAY, -2, @Today)), DATEADD(HOUR, 15, DATEADD(DAY, -2, @Today)), 'Completed', DATEADD(DAY, -1, DATEADD(HOUR, 14, DATEADD(DAY, -2, @Today)))),
(16, 1, 2, DATEADD(HOUR, 10, DATEADD(DAY, 1, @Today)), DATEADD(HOUR, 11, DATEADD(DAY, 1, @Today)), 'Confirmed', DATEADD(DAY, -1, DATEADD(HOUR, 10, DATEADD(DAY, 1, @Today)))),
(17, 2, 2, DATEADD(HOUR, 11, DATEADD(DAY, 1, @Today)), DATEADD(HOUR, 12, DATEADD(DAY, 1, @Today)), 'Confirmed', DATEADD(DAY, -1, DATEADD(HOUR, 11, DATEADD(DAY, 1, @Today)))),
(18, 10, 9, DATEADD(HOUR, 10, DATEADD(DAY, 1, @Today)), DATEADD(HOUR, 11, DATEADD(DAY, 1, @Today)), 'Requested', DATEADD(DAY, -1, DATEADD(HOUR, 10, DATEADD(DAY, 1, @Today)))),
(19, 3, 3, DATEADD(HOUR, 9, DATEADD(DAY, 1, @Today)), DATEADD(HOUR, 10, DATEADD(DAY, 1, @Today)), 'Cancelled', DATEADD(DAY, -1, DATEADD(HOUR, 9, DATEADD(DAY, 1, @Today)))),
(20, 4, 8, DATEADD(HOUR, 14, DATEADD(DAY, 1, @Today)), DATEADD(HOUR, 15, DATEADD(DAY, 1, @Today)), 'Cancelled', DATEADD(DAY, -1, DATEADD(HOUR, 14, DATEADD(DAY, 1, @Today))));
SET IDENTITY_INSERT dbo.Reservation OFF;

SET IDENTITY_INSERT dbo.ChargingSession ON;
INSERT INTO dbo.ChargingSession (SessionID, ReservationID, ActualStartTime, ActualEndTime, EnergyDeliveredKWh, AppliedTariffPerKWh, Status) VALUES
(1, 1, DATEADD(HOUR, 9, DATEADD(DAY, -3, @Today)), DATEADD(HOUR, 10, DATEADD(DAY, -3, @Today)), 15, 10, 'Completed'),
(2, 2, DATEADD(HOUR, 9, DATEADD(DAY, -3, @Today)), DATEADD(HOUR, 10, DATEADD(DAY, -3, @Today)), 25, 15, 'Completed'),
(3, 3, DATEADD(HOUR, 10, DATEADD(DAY, -3, @Today)), DATEADD(HOUR, 11, DATEADD(DAY, -3, @Today)), 12, 11, 'Completed'),
(4, 4, DATEADD(HOUR, 10, DATEADD(DAY, -3, @Today)), DATEADD(HOUR, 11, DATEADD(DAY, -3, @Today)), 30, 14, 'Completed'),
(5, 5, DATEADD(HOUR, 11, DATEADD(DAY, -3, @Today)), DATEADD(HOUR, 12, DATEADD(DAY, -3, @Today)), 18, 10, 'Completed'),
(6, 6, DATEADD(HOUR, 12, DATEADD(DAY, -3, @Today)), DATEADD(HOUR, 13, DATEADD(DAY, -3, @Today)), 10, 10, 'Completed'),
(7, 7, DATEADD(HOUR, 9, DATEADD(DAY, -3, @Today)), DATEADD(HOUR, 10, DATEADD(DAY, -3, @Today)), 8, 11, 'Completed'),
(8, 8, DATEADD(HOUR, 10, DATEADD(DAY, -3, @Today)), DATEADD(HOUR, 11, DATEADD(DAY, -3, @Today)), 14, 11, 'Completed'),
(9, 9, DATEADD(HOUR, 9, DATEADD(DAY, -3, @Today)), DATEADD(HOUR, 10, DATEADD(DAY, -3, @Today)), 16, 9, 'Completed'),
(10, 10, DATEADD(HOUR, 9, DATEADD(DAY, -2, @Today)), DATEADD(HOUR, 10, DATEADD(DAY, -2, @Today)), 20, 12, 'Completed'),
(11, 11, DATEADD(HOUR, 10, DATEADD(DAY, -2, @Today)), DATEADD(HOUR, 11, DATEADD(DAY, -2, @Today)), 22, 15, 'Completed'),
(12, 12, DATEADD(HOUR, 11, DATEADD(DAY, -2, @Today)), DATEADD(HOUR, 12, DATEADD(DAY, -2, @Today)), 18, 15, 'Completed'),
(13, 13, DATEADD(HOUR, 12, DATEADD(DAY, -2, @Today)), DATEADD(HOUR, 13, DATEADD(DAY, -2, @Today)), 35, 14, 'Completed'),
(14, 14, DATEADD(HOUR, 13, DATEADD(DAY, -2, @Today)), DATEADD(HOUR, 14, DATEADD(DAY, -2, @Today)), 24, 12, 'Completed'),
(15, 15, DATEADD(HOUR, 14, DATEADD(DAY, -2, @Today)), DATEADD(HOUR, 15, DATEADD(DAY, -2, @Today)), 12, 10, 'Completed');
SET IDENTITY_INSERT dbo.ChargingSession OFF;

SET IDENTITY_INSERT dbo.Invoice ON;
INSERT INTO dbo.Invoice (InvoiceID, SessionID, Amount, InvoiceDate, PaymentStatus, PaidAt) VALUES
(1, 1, 150, DATEADD(HOUR, 10, DATEADD(DAY, -3, @Today)), 'Paid', DATEADD(HOUR, 10, DATEADD(DAY, -3, @Today))),
(2, 2, 375, DATEADD(HOUR, 10, DATEADD(DAY, -3, @Today)), 'Paid', DATEADD(HOUR, 10, DATEADD(DAY, -3, @Today))),
(3, 3, 132, DATEADD(HOUR, 11, DATEADD(DAY, -3, @Today)), 'Paid', DATEADD(HOUR, 11, DATEADD(DAY, -3, @Today))),
(4, 4, 420, DATEADD(HOUR, 11, DATEADD(DAY, -3, @Today)), 'Paid', DATEADD(HOUR, 11, DATEADD(DAY, -3, @Today))),
(5, 5, 180, DATEADD(HOUR, 12, DATEADD(DAY, -3, @Today)), 'Paid', DATEADD(HOUR, 12, DATEADD(DAY, -3, @Today))),
(6, 6, 100, DATEADD(HOUR, 13, DATEADD(DAY, -3, @Today)), 'Paid', DATEADD(HOUR, 13, DATEADD(DAY, -3, @Today))),
(7, 7, 88, DATEADD(HOUR, 10, DATEADD(DAY, -3, @Today)), 'Paid', DATEADD(HOUR, 10, DATEADD(DAY, -3, @Today))),
(8, 8, 154, DATEADD(HOUR, 11, DATEADD(DAY, -3, @Today)), 'Paid', DATEADD(HOUR, 11, DATEADD(DAY, -3, @Today))),
(9, 9, 144, DATEADD(HOUR, 10, DATEADD(DAY, -3, @Today)), 'Paid', DATEADD(HOUR, 10, DATEADD(DAY, -3, @Today))),
(10, 10, 240, DATEADD(HOUR, 10, DATEADD(DAY, -2, @Today)), 'Paid', DATEADD(HOUR, 10, DATEADD(DAY, -2, @Today))),
(11, 11, 330, DATEADD(HOUR, 11, DATEADD(DAY, -2, @Today)), 'Paid', DATEADD(HOUR, 11, DATEADD(DAY, -2, @Today))),
(12, 12, 270, DATEADD(HOUR, 12, DATEADD(DAY, -2, @Today)), 'Paid', DATEADD(HOUR, 12, DATEADD(DAY, -2, @Today))),
(13, 13, 490, DATEADD(HOUR, 13, DATEADD(DAY, -2, @Today)), 'Paid', DATEADD(HOUR, 13, DATEADD(DAY, -2, @Today))),
(14, 14, 288, DATEADD(HOUR, 14, DATEADD(DAY, -2, @Today)), 'Paid', DATEADD(HOUR, 14, DATEADD(DAY, -2, @Today))),
(15, 15, 120, DATEADD(HOUR, 15, DATEADD(DAY, -2, @Today)), 'Paid', DATEADD(HOUR, 15, DATEADD(DAY, -2, @Today)));
SET IDENTITY_INSERT dbo.Invoice OFF;

COMMIT TRANSACTION;
PRINT '105 sample records inserted successfully.';
GO