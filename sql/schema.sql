USE master;
GO
IF DB_ID('SmartEVChargingDB') IS NULL CREATE DATABASE SmartEVChargingDB;
GO
USE SmartEVChargingDB;
GO
CREATE TABLE Station(
    StationID INT IDENTITY PRIMARY KEY, 
    StationName NVARCHAR(100) NOT NULL, 
    City NVARCHAR(50) NOT NULL,
    Address NVARCHAR(250) NOT NULL, 
    Status VARCHAR(20) NOT NULL DEFAULT 'Active' CHECK(Status IN ('Active','Inactive')), 
    UNIQUE(StationName,City,Address));

CREATE TABLE ConnectorType(
    ConnectorTypeID INT IDENTITY PRIMARY KEY, 
    ConnectorName NVARCHAR(50) NOT NULL UNIQUE, 
    CurrentType VARCHAR(10) NOT NULL CHECK(CurrentType IN ('AC','DC')));

CREATE TABLE Charger(
    ChargerID INT IDENTITY PRIMARY KEY, 
    StationID INT NOT NULL REFERENCES Station, 
    ConnectorTypeID INT NOT NULL REFERENCES ConnectorType, 
    ChargerCode VARCHAR(30) NOT NULL UNIQUE, 
    PowerRatingKW DECIMAL(8,2) NOT NULL CHECK(PowerRatingKW>0), 
    TariffPerKWh DECIMAL(10,2) NOT NULL CHECK(TariffPerKWh>0), 
    Status VARCHAR(20) NOT NULL DEFAULT 'Available' CHECK(Status IN ('Available','Charging','Maintenance','Inactive')));


CREATE TABLE Driver(DriverID INT IDENTITY PRIMARY KEY, 
FirstName NVARCHAR(50) NOT NULL, 
LastName NVARCHAR(50) NOT NULL, 
Email NVARCHAR(100) NOT NULL UNIQUE, 
Phone VARCHAR(15) NOT NULL UNIQUE, 
WalletBalance DECIMAL(12,2) NOT NULL DEFAULT 0 CHECK(WalletBalance>=0), 
RegisteredDate DATETIME2(0) NOT NULL DEFAULT GETDATE());

CREATE TABLE Vehicle(
    VehicleID INT IDENTITY PRIMARY KEY, 
    DriverID INT NOT NULL REFERENCES Driver, 
    RegistrationNumber VARCHAR(20) NOT NULL UNIQUE,
    Manufacturer NVARCHAR(50) NOT NULL, 
    Model NVARCHAR(50) NOT NULL, 
    BatteryCapacityKWh DECIMAL(8,2) NOT NULL CHECK(BatteryCapacityKWh>0));

CREATE TABLE VehicleConnector(
    VehicleID INT NOT NULL REFERENCES Vehicle, 
    ConnectorTypeID INT NOT NULL REFERENCES ConnectorType, 
    PRIMARY KEY(VehicleID,ConnectorTypeID));


CREATE TABLE Reservation(
    ReservationID INT IDENTITY PRIMARY KEY, 
    VehicleID INT NOT NULL REFERENCES Vehicle, 
    ChargerID INT NOT NULL REFERENCES Charger, 
    StartTime DATETIME2(0) NOT NULL, 
    EndTime DATETIME2(0) NOT NULL CHECK(EndTime>StartTime), 
    Status VARCHAR(20) NOT NULL DEFAULT 'Requested' CHECK(Status IN ('Requested','Confirmed','Completed','Cancelled')), 
    CreatedAt DATETIME2(0) NOT NULL DEFAULT GETDATE());

CREATE TABLE ChargingSession(
    SessionID INT IDENTITY PRIMARY KEY, 
    ReservationID INT NOT NULL UNIQUE REFERENCES Reservation, 
    ActualStartTime DATETIME2(0) NOT NULL, 
    ActualEndTime DATETIME2(0) NULL, EnergyDeliveredKWh DECIMAL(10,3) NOT NULL DEFAULT 0 CHECK(EnergyDeliveredKWh>=0), 
    AppliedTariffPerKWh DECIMAL(10,2) NOT NULL CHECK(AppliedTariffPerKWh>0), 
    Status VARCHAR(20) NOT NULL DEFAULT 'InProgress' CHECK(Status IN ('InProgress','Completed')), 
    CHECK(ActualEndTime IS NULL OR ActualEndTime>ActualStartTime), 
    CHECK((Status='InProgress' AND ActualEndTime IS NULL) OR (Status='Completed' AND ActualEndTime IS NOT NULL)));

CREATE TABLE Invoice(
    InvoiceID INT IDENTITY PRIMARY KEY, 
    SessionID INT NOT NULL UNIQUE REFERENCES ChargingSession, 
    Amount DECIMAL(12,2) NOT NULL CHECK(Amount>=0), 
    InvoiceDate DATETIME2(0) NOT NULL DEFAULT GETDATE(), 
    PaymentStatus VARCHAR(20) NOT NULL DEFAULT 'Pending' CHECK(PaymentStatus IN ('Pending','Paid')), PaidAt DATETIME2(0) NULL, 
    CHECK((PaymentStatus='Pending' AND PaidAt IS NULL) OR (PaymentStatus='Paid' AND PaidAt IS NOT NULL AND PaidAt>=InvoiceDate)));

CREATE INDEX IX_Reservation_Charger_Time ON Reservation(
    ChargerID,StartTime,EndTime) INCLUDE(Status);

CREATE INDEX IX_Station_City ON Station(City);

CREATE INDEX IX_Charger_Station_Connector ON Charger(StationID,ConnectorTypeID);
GO


SELECT * from Station
SELECT * from Charger
SELECT * from ConnectorType
SELECT * from Driver

SELECT * from Vehicle
SELECT * from VehicleConnector
SELECT * from Reservation
SELECT * from ChargingSession

SELECT * from Invoice
