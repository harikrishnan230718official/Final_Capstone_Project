# Smart EV Charging Network Manager

A menu-driven, database-backed console application for managing EV charging stations, chargers, drivers, vehicles, reservations, charging sessions, invoices, reports, and activity logs.

> **Project track:** Python  
> **Relational database:** Microsoft SQL Server (T-SQL)  
> **Activity logging:** MongoDB  
> **Application type:** Console application  
> **Python version in the capstone brief:** Python 3.13

---

## 1. Project overview

The Smart EV Charging Network Manager addresses two operational problems:

- EV drivers need to find chargers compatible with their vehicles, reserve a time slot, charge their vehicles, and pay for the energy consumed.
- Station operators need to manage stations and chargers and understand station utilisation and charging revenue.

The application provides a console menu for both driver-facing and operator-facing workflows. It is designed as a layered Python application. It does not require a web page, GUI, or REST API.

### Main actors

| Actor | Main responsibilities |
|---|---|
| Driver | Register, add a vehicle, maintain wallet balance, reserve a compatible charger, charge, and pay |
| Station operator | Manage stations and chargers, review reservations, monitor invoices, and view reports |

## 2. Functional requirements

| Requirement | Implementation |
|---|---|
| FR1 – Station and charger management | Add, update, deactivate, list, and search stations and chargers |
| FR2 – Driver and vehicle registration | Register drivers and vehicles and save the connector types supported by each vehicle |
| FR3 – Charger search | Search chargers using city and connector type |
| FR4 – Reservation | Reserve a charger for a time slot, confirm a reservation, and cancel a reservation |
| FR5 – Charging and billing | Start and end a charging session, record energy delivered, calculate an invoice, and deduct the invoice amount from the driver's wallet |

The application menu currently exposes 29 operations, plus Exit. The number of menu choices is an implementation decision; the capstone brief requires coverage of FR1–FR5 and R1–R3, not a particular menu count.

## 3. Business rules

| Rule | Validation |
|---|---|
| BR1 | Two active reservations for the same charger must not overlap |
| BR2 | A vehicle can only reserve a charger with a connector type supported by that vehicle |
| BR3 | A charger in Maintenance status cannot be reserved |
| BR4 | An invoice cannot be settled when the driver's wallet balance is less than the invoice amount |

The service layer validates these rules and raises project-specific exceptions when a rule is violated. The main module catches errors and displays a friendly message.

## 4. Technology stack

- Python 3.13 (as specified in the capstone brief)
- Microsoft SQL Server and T-SQL for relational business data
- `pyodbc` for SQL Server connectivity
- MongoDB and `pymongo` for activity logs
- `unittest` for automated tests
- `decimal.Decimal` for monetary calculations
- Python `abc.ABC` for service contracts
- VS Code or another Python IDE

**Important:** Monetary calculations use `Decimal`, not binary floating-point values.

## 5. Architecture and folder structure

The project follows a layered structure. Entity classes hold data and properties; service classes contain validation and business operations; utility classes handle configuration and connections; and the main module handles console interaction.

```text
EVmanagement/
│
├── entity/
│   ├── __init__.py
│   ├── station.py
│   ├── connector_type.py
│   ├── charger.py
│   ├── driver.py
│   ├── vehicle.py
│   ├── vehicle_connector.py
│   ├── reservation.py
│   ├── charging_session.py
│   └── invoice.py
│
├── dao/
│   ├── __init__.py
│   ├── interfaces.py
│   ├── base_service.py
│   ├── station_service.py
│   ├── charger_service.py
│   ├── driver_service.py
│   ├── vehicle_service.py
│   ├── reservation_service.py
│   ├── charging_service.py
│   ├── invoice_service.py
│   ├── report_service.py
│   └── activity_log_service.py
│
├── exception/
│   ├── __init__.py
│   └── custom_exceptions.py
│
├── util/
│   ├── __init__.py
│   ├── property_util.py
│   ├── db_connection.py
│   └── mongo_connection.py
│
├── config/
│   ├── db.properties
│   └── db.properties.example
│
├── main/
│   ├── __init__.py
│   └── main_module.py
│
├── sql/
│   ├── schema.sql
│   ├── sample_data.sql
│   └── reports.sql
│
├── tests/
│   ├── __init__.py
│   ├── test_rules.py
│   └── test_reports_integration.py
│
├── test_connections.py
├── requirements.txt
├── .gitignore
└── README.md
```

Some local copies may contain additional helper files. Keep the folder names and imports consistent with the actual repository.

## 6. Agile Methodology – Sprint-wise Execution

The project was developed using the **Agile Scrum methodology**. Development activities were divided into three sprints over a planned period of 7 days.

### Sprint Overview

| Sprint | Duration | Sprint Goal |
|---|---|---|
| Sprint 1 | Days 1–3 | Database and Domain Model |
| Sprint 2 | Days 4–7 | Data Access and Business Logic |
| Sprint 3 | Days 8–10 | Application, Testing and Delivery |

### Sprint 1 – Database and Domain Model (Days 1–2)

**Sprint Goal:** Design the database, identify project entities, and establish the initial application structure.

| Reference | Activities |
|---|---|
| S1-O1 | Create Git repository and organise project structure. |
| S1-O2 | Design the ER diagram and database relationships. |
| S1-O3 | Create SQL tables, constraints, and sample data. |
| S1-O4 | Prepare SQL queries for reports R1–R3. |
| S1-O5 | Develop entity classes with attributes, constructors, getters, and setters. |

**Sprint Deliverables:**

- GitHub repository.
- ER diagram.
- SQL database scripts.
- Report query scripts.
- Entity classes.
- `sprint-1` Git tag.

### Sprint 2 – Data Access and Business Logic (Days 2–5)

**Sprint Goal:** Establish database connectivity and implement business operations and validation rules.

| Reference | Activities |
|---|---|
| S2-O1 | Configure SQL Server and MongoDB connectivity. |
| S2-O2 | Define service interfaces covering FR1–FR5. |
| S2-O3 | Implement custom exceptions. |
| S2-O4 | Implement service operations and business rules BR1–BR4. |
| S2-O5 | Review code quality and database connection handling. |

**Sprint Deliverables:**

- Configuration and database utility classes.
- Service interfaces and implementations.
- Custom exception classes.
- Database-connected business operations.
- Code review notes.
- `sprint-2` Git tag.

### Sprint 3 – Application, Testing and Delivery (Days 5–7)

**Sprint Goal:** Integrate all modules, complete application testing, and prepare the project for final demonstration.

| Reference | Activities |
|---|---|
| S3-O1 | Develop a loop-driven console application using MainModule. |
| S3-O2 | Implement input validation and exception handling. |
| S3-O3 | Develop and execute at least 15 unit tests. |
| S3-O4 | Prepare README and project documentation. |
| S3-O5 | Complete final submission and project demonstration. |

**Sprint Deliverables:**

- Working console application.
- Input validation and exception handling.
- Unit and integration test reports.
- README documentation.
- Final project ZIP or GitHub repository.
- `sprint-3` Git tag.
- 10-minute project demonstration.

---
### Layer responsibilities

| Layer | Responsibility |
|---|---|
| `entity` | Models Station, Charger, Driver, Vehicle, Reservation, ChargingSession, Invoice, and connector data |
| `dao` | Abstract service contracts and database/business operations |
| `exception` | Base and specific application exceptions |
| `util` | Read configuration and create SQL Server/MongoDB connections |
| `main` | Read console input, call services, and display results |
| `tests` | Verify business rules, validation, lifecycle, calculations, and reports |
| `sql` | Create schema, insert sample data, and define report queries |

## 6. Database design

The SQL Server database used by the project is named **SmartEVChargingDB**.

The implementation contains nine relational tables:

1. `Station`
2. `Charger`
3. `ConnectorType`
4. `Driver`
5. `Vehicle`
6. `VehicleConnector` – junction table
7. `Reservation`
8. `ChargingSession`
9. `Invoice`

### Key relationships

- One Station can have many Chargers.
- One ConnectorType can be assigned to many Chargers.
- One Driver can register many Vehicles.
- Vehicle and ConnectorType have a many-to-many relationship through `VehicleConnector`.
- One Vehicle can have many Reservations.
- One Charger can have many Reservations over different time slots.
- A Reservation can have at most one ChargingSession.
- A ChargingSession can have at most one Invoice.

### Why `VehicleConnector` is required

A vehicle may support more than one connector type, and a connector type may be supported by many vehicles. The `VehicleConnector` table resolves this many-to-many relationship using a composite key made from `VehicleID` and `ConnectorTypeID`.

### Data integrity

The schema uses primary keys, foreign keys, unique constraints, check constraints, and not-null constraints where appropriate. Reservation time validation and business-rule checks are also enforced in the service layer.

The SQL scripts are separated:

- `sql/schema.sql` – creates tables, keys, constraints, indexes, and supporting views.
- `sql/sample_data.sql` – inserts sample/master and transaction data.
- `sql/reports.sql` – contains report queries/views.

**Database setup warning:** Run the schema script only on a new/empty project database. It is not safe to rerun blindly against an already populated database. Run the sample-data script once unless you have intentionally reset the database.


## 6A. Entity Relationship Diagram (ER Diagram)

The following ER diagram represents the nine-table SQL Server design. `VehicleConnector` is the junction table that resolves the many-to-many relationship between vehicles and connector types.

```mermaid
erDiagram
    STATION ||--o{ CHARGER : contains
    CONNECTOR_TYPE ||--o{ CHARGER : supports
    DRIVER ||--o{ VEHICLE : owns
    VEHICLE ||--o{ VEHICLE_CONNECTOR : maps
    CONNECTOR_TYPE ||--o{ VEHICLE_CONNECTOR : maps
    VEHICLE ||--o{ RESERVATION : makes
    CHARGER ||--o{ RESERVATION : receives
    RESERVATION ||--o| CHARGING_SESSION : produces
    CHARGING_SESSION ||--o| INVOICE : generates

    STATION {
        int StationID PK
        string StationName
        string City
        string Address
        string Status
    }
    CONNECTOR_TYPE {
        int ConnectorTypeID PK
        string ConnectorName UK
        string CurrentType
    }
    CHARGER {
        int ChargerID PK
        int StationID FK
        int ConnectorTypeID FK
        string ChargerCode UK
        decimal PowerRatingKW
        decimal TariffPerKWh
        string Status
    }
    DRIVER {
        int DriverID PK
        string FirstName
        string LastName
        string Email UK
        string Phone UK
        decimal WalletBalance
    }
    VEHICLE {
        int VehicleID PK
        int DriverID FK
        string RegistrationNumber UK
        string Manufacturer
        string Model
        decimal BatteryCapacityKWh
    }
    VEHICLE_CONNECTOR {
        int VehicleID PK, FK
        int ConnectorTypeID PK, FK
    }
    RESERVATION {
        int ReservationID PK
        int VehicleID FK
        int ChargerID FK
        datetime StartTime
        datetime EndTime
        string Status
    }
    CHARGING_SESSION {
        int SessionID PK
        int ReservationID FK, UK
        datetime ActualStartTime
        datetime ActualEndTime
        decimal EnergyDeliveredKWh
        decimal AppliedTariffPerKWh
        string Status
    }
    INVOICE {
        int InvoiceID PK
        int SessionID FK, UK
        decimal Amount
        datetime InvoiceDate
        string PaymentStatus
        datetime PaidAt
    }
```

### ER diagram explanation

- **Station–Charger:** one station can contain multiple chargers; each charger belongs to one station.
- **ConnectorType–Charger:** each charger uses one connector type; the same connector type can be used by many chargers.
- **Driver–Vehicle:** one driver can register multiple vehicles; each vehicle is linked to one driver.
- **Vehicle–ConnectorType:** many-to-many. The `VehicleConnector` junction table stores each supported connector mapping.
- **Vehicle–Reservation:** a vehicle can have multiple reservations over time.
- **Charger–Reservation:** a charger can have multiple reservations in different time slots.
- **Reservation–ChargingSession:** a reservation can have zero or one charging session.
- **ChargingSession–Invoice:** a completed charging session can have zero or one invoice.

### Normalisation and integrity

The design separates station, charger, driver, vehicle, connector, reservation, session, and invoice data to reduce duplication. Foreign keys enforce valid relationships; unique constraints protect identifiers such as email, phone, charger code, and vehicle registration number. The junction table avoids storing multiple connector IDs in one vehicle column.

## 6B. System Architecture Diagram

```mermaid
flowchart TB
    U[Driver / Station Operator] --> CLI[Console Menu - main_module.py]
    CLI --> SVC[Service Layer - dao]
    SVC --> ENT[Entity Models - entity]
    SVC --> EX[Custom Exceptions - exception]
    SVC --> UTIL[Utility Layer - util]
    UTIL --> CFG[Configuration - config/db.properties]
    UTIL --> SQL[(SQL Server)]
    SVC --> LOG[ActivityLogService]
    LOG --> MONGO[(MongoDB Activity Logs)]
    TEST[unittest Test Suite] --> SVC
    SQLSCRIPT[SQL Scripts: schema, sample data, reports] --> SQL
```

### Architecture flow

1. The user selects an operation from the console menu.
2. The main module collects and validates basic input formats, then calls the relevant service.
3. The service layer applies business rules and performs parameterised SQL operations.
4. Entity classes represent business records and expose properties.
5. The utility layer reads settings and provides SQL Server and MongoDB connections.
6. Multi-table SQL operations use transactions: commit on success and rollback on failure.
7. Successful business operations are sent to MongoDB as activity log documents.
8. The report service executes report queries/views and returns results to the console.
9. The unit test suite checks service behaviour, validation, business rules, and report results.

### Why this architecture?

- **Separation of concerns:** console input, business rules, data models, and database connectivity are kept in separate modules.
- **Maintainability:** a change to a business rule can usually be made in the relevant service without rewriting the menu.
- **Testability:** services can be tested independently using controlled inputs and test database connections.
- **Reusability:** common validation and transaction handling are placed in `BaseService`.
- **Auditability:** MongoDB activity logs provide a separate record of successful operations.

## 6C. Detailed Module Responsibilities

| Module | Main responsibility | Examples of operations |
|---|---|---|
| `StationService` | Manage station records | Add, update, search, list, deactivate |
| `ChargerService` | Manage charger records and status | Add, update, search, list, deactivate |
| `DriverService` | Manage driver and wallet data | Register, list, recharge |
| `VehicleService` | Manage vehicles and connector mappings | Register, list, validate supported connectors |
| `ReservationService` | Enforce reservation rules and lifecycle | Reserve, confirm, cancel, list |
| `ChargingService` | Control charging session and settlement | Start, end, calculate energy charge, update related records |
| `InvoiceService` | Retrieve invoice information | List invoices |
| `ReportService` | Provide management reports | Station utilisation, city revenue, driver energy ranking |
| `ActivityLogService` | Record and query activity | Insert logs, search by ID/date, aggregate operation counts |

## 6D. Reservation and Charging State Details

| Record | State | Meaning |
|---|---|---|
| Reservation | Requested | A reservation request has been created |
| Reservation | Confirmed | The charger and time slot have been confirmed |
| Reservation | Cancelled | The reservation has been cancelled |
| Reservation | Completed | The charging workflow has completed |
| Charging session | InProgress | Charging has started and has not yet ended |
| Charging session | Completed | Energy has been recorded and the session is closed |
| Invoice | Pending | Invoice exists but payment has not been settled |
| Invoice | Paid | Wallet settlement succeeded |

A charger is normally marked `Charging` while a session is active and returned to `Available` after successful completion. The service layer must also protect against invalid state transitions, such as starting an unconfirmed reservation.

## 6E. Example Demonstration Data

Use the IDs returned by the application rather than assuming that identity values are fixed.

| Item | Example value |
|---|---|
| Test station | EV Test Station |
| City | Namakkal |
| Charger code | EVTEST001 |
| Power rating | 60 kW |
| Tariff | ₹13.00 per kWh |
| Test driver | Test Driver |
| Test vehicle registration | TN88EV2026 |
| Energy delivered | 20 kWh |
| Expected invoice | ₹260.00 |

For a successful payment, ensure the driver's wallet contains at least ₹260.00 before ending the charging session. For the insufficient-wallet test, use a separate driver with a balance lower than the expected invoice.

## 6F. Trainer Presentation – Suggested Explanation

**Problem:** EV drivers need a reliable way to find a compatible charger and reserve it. Operators need to manage charger availability and understand network performance.

**Solution:** The application provides a console-based workflow from registration to payment. SQL Server stores the business data, while MongoDB stores activity logs.

**Important design choice:** Vehicle and connector type are many-to-many, so a junction table is used. This avoids storing a list of connector IDs in a single database column.

**Important reliability choice:** Ending a charging session updates several related records. These updates are placed in one SQL transaction so that a failure can roll back the operation rather than leave inconsistent data.

**Important business validation:** The system checks reservation overlap, connector compatibility, charger maintenance status, and wallet balance before completing the relevant operation.

**Reports:** The three reports help the operator understand charger utilisation, revenue by city, and energy consumption by driver.


## 7. Reservation and charging workflow

```text
Register Driver
      |
Register Vehicle + supported connector types
      |
Search compatible charger by city and connector
      |
Create Reservation (Requested)
      |
Confirm Reservation
      |
Start Charging Session (InProgress)
      |
End Session + enter energy delivered
      |
Calculate Invoice
      |
Check Wallet Balance
      |
If sufficient: deduct wallet amount, mark invoice Paid,
complete session and reservation, release charger
If insufficient: reject settlement and roll back the
related SQL transaction
```

### Invoice calculation

The invoice amount is calculated as:

`Invoice Amount = Energy Delivered (kWh) × Tariff per kWh`

Example:

- Energy delivered = 20 kWh
- Tariff = ₹13.00 per kWh
- Invoice = 20 × 13 = **₹260.00**

The wallet is debited only when the balance is sufficient and the payment transaction succeeds.

## 8. Transaction management

Operations that update related records are executed inside a SQL transaction. The transaction commits when all required database updates succeed. If an exception occurs, the transaction is rolled back to avoid partially applied changes.

For example, ending a charging session can update the charging session, invoice, driver's wallet, reservation, and charger status. These related updates should succeed or fail together.

## 9. MongoDB activity logging

SQL Server stores the relational business records. MongoDB stores activity log documents.

Each successful business operation is intended to create an activity document containing:

- Operation name
- Related record ID
- Actor / person who performed the operation
- UTC date and time
- `details` sub-document

The menu supports:

1. Searching activity logs by record ID
2. Searching activity logs by UTC date range
3. Counting activity documents by operation type using MongoDB aggregation

MongoDB connection settings must be stored in the configuration file, not hard-coded in Python source code.

> Activity logging is a separate audit concern. A log-write warning should not be confused with a SQL transaction failure if the SQL business operation has already committed. Check the console warning and MongoDB connection when validating logs.

## 10. Console menu

The current main module provides the following menu operations:

| Option | Operation |
|---:|---|
| 1 | Add station |
| 2 | Update station |
| 3 | Remove station |
| 4 | List stations |
| 5 | Search stations by city |
| 6 | Add charger |
| 7 | Update charger |
| 8 | Remove charger |
| 9 | List chargers |
| 10 | Search chargers |
| 11 | Register driver |
| 12 | List drivers |
| 13 | Recharge wallet |
| 14 | Register vehicle |
| 15 | List vehicles |
| 16 | Reserve charger |
| 17 | Confirm reservation |
| 18 | Cancel reservation |
| 19 | List reservations |
| 20 | Start charging |
| 21 | End charging |
| 22 | List invoices |
| 23 | R1 – Station utilisation |
| 24 | R2 – Revenue per city |
| 25 | R3 – Driver energy ranking |
| 26 | Search activity logs by record ID |
| 27 | Search activity logs by date range |
| 28 | Activity operation counts |
| 29 | List connector types |
| 0 | Exit |

## 11. Reports

| Report | Description |
|---|---|
| R1 – Station utilisation | Calculates the utilisation percentage for each station based on charger usage and available capacity for the reporting period |
| R2 – Revenue per city | Aggregates paid invoice revenue by station city |
| R3 – Driver energy ranking | Ranks drivers by total energy consumed in completed charging sessions |

The exact reporting period and calculation definitions are implemented in `sql/reports.sql`. Review that script when explaining report boundaries to the trainer.

## 12. Setup and installation

### Prerequisites

- Python 3.13 (or the Python version configured for your training environment)
- Microsoft SQL Server accessible from the machine
- MongoDB accessible from the machine
- SQL Server ODBC Driver compatible with `pyodbc`
- Docker, if SQL Server or MongoDB is running in containers

### 12.1 Clone the repository

```bash
git clone <YOUR_GITHUB_REPOSITORY_URL>
cd EVmanagement
```

Replace the placeholder with the actual repository URL.

### 12.2 Create and activate a virtual environment

**Fedora / Linux**

```bash
python3 -m venv .venv
source .venv/bin/activate
```

**Windows PowerShell**

```powershell
py -3 -m venv .venv
.venv\Scripts\Activate.ps1
```

### 12.3 Install dependencies

```bash
python -m pip install --upgrade pip
pip install -r requirements.txt
```

### 12.4 Configure SQL Server and MongoDB

Copy the example settings file:

```bash
cp config/db.properties.example config/db.properties
```

On Windows PowerShell:

```powershell
Copy-Item config/db.properties.example config/db.properties
```

Edit `config/db.properties` and enter your local values. The exact property names must match the keys read by `util/property_util.py`.

Example configuration shape (use the exact key names from your project's example file):

```properties
# SQL Server
db.server=localhost
db.port=1433
db.name=SmartEVChargingDB
db.username=sa
db.password=CHANGE_ME
db.driver=ODBC Driver 18 for SQL Server
db.encrypt=yes
db.trust_server_certificate=yes

# MongoDB
mongo.uri=mongodb://localhost:27017/
mongo.database=SmartEVChargingLogs
```

Do not commit real passwords, tokens, or private connection strings. Keep `config/db.properties` out of Git and commit only the example file.

### 12.5 Create and populate the SQL Server database

1. Create the database `SmartEVChargingDB` in SQL Server if it does not exist.
2. Open `sql/schema.sql` in SQL Server Management Studio, Azure Data Studio, or another SQL client.
3. Run `schema.sql` once against the intended database.
4. Run `sample_data.sql` once.
5. Run `reports.sql` to create/check report views and queries if the script is written for execution.

Check the database name and connection settings before running scripts. Do not rerun table-creation statements against a populated database unless the script has been deliberately made idempotent or the database has been reset.

### 12.6 Start MongoDB

If MongoDB is running in Docker with the container name `mongodb`:

```bash
docker start mongodb
docker ps
```

Confirm that the configured MongoDB port is published and reachable.

### 12.7 Test database connections

```bash
python test_connections.py
```

This helper should verify the SQL Server and MongoDB connections. If a connection fails, check the container status, port mapping, credentials, database name, ODBC driver, and settings file.

## 13. Run the application

From the project root, with the virtual environment activated:

```bash
python -m main.main_module
```

Choose a menu number and follow the prompts. Enter date/time values in the format requested by the application:

```text
YYYY-MM-DD HH:MM
```

Choose `0` to exit.

## 14. Run automated tests

```bash
python -m unittest discover -s tests -v
```

Use a separate test database for integration tests where possible. Avoid running tests against production or important demo data. Some integration tests may be skipped when the required database services or test configuration are unavailable.

Record the actual test output at the time of submission. Do not claim all tests passed unless the latest test run confirms it.

## 15. Recommended validation and demo scenarios

Use fresh test records and IDs returned by the application. Do not assume identity values will always be the same.

### Scenario A – Successful reservation

1. Register a driver.
2. Register a vehicle with a supported connector type.
3. Add or select an active station and available charger.
4. Reserve a future time slot.
5. Confirm the reservation.
6. Verify the reservation status.

### Scenario B – BR1 overlapping reservation

1. Create a reservation for a charger.
2. Attempt another reservation on the same charger with an overlapping time range.
3. Confirm that the second reservation is rejected.

### Scenario C – BR2 incompatible connector

1. Register a vehicle with connector type A.
2. Select a charger with connector type B.
3. Attempt to reserve it.
4. Confirm that the application rejects the reservation.

### Scenario D – BR3 maintenance charger

1. Set a charger status to `Maintenance`.
2. Attempt a reservation.
3. Confirm that the reservation is rejected.
4. Restore the charger status after the test if required.

### Scenario E – Successful charging and payment

1. Confirm a reservation whose start time is currently valid.
2. Start the charging session.
3. End the session and enter energy delivered.
4. Verify the invoice amount, invoice status, wallet deduction, session status, reservation status, and charger status.

Example calculation: 20 kWh × ₹13.00/kWh = ₹260.00.

### Scenario F – BR4 insufficient wallet balance

1. Use a driver whose wallet balance is lower than the expected invoice.
2. Complete the charging workflow up to invoice settlement.
3. Attempt to settle the invoice.
4. Verify that settlement is rejected and that the SQL transaction does not leave partially updated records.

### Scenario G – Reports and activity log

1. Run R1, R2, and R3.
2. Search MongoDB activity logs by a known record ID.
3. Search by a UTC date range.
4. Run operation counts and explain the aggregation result.

## 16. Testing coverage

The capstone brief requires at least 15 tests in total and specifically asks for:

- BR1: allowed and rejected cases
- BR2: allowed and rejected cases
- BR3: allowed and rejected cases
- BR4: allowed and rejected cases
- Reservation/charging lifecycle and invoice calculation using at least two value sets
- R1, R2, and R3 expected report results
- Not-found exception
- Empty or invalid input validation

The project test suite should be checked against each item above. The existence of a test file alone does not prove that every scenario is covered; inspect the individual test methods and latest test output before final submission.

## 17. Assumptions and implementation notes

1. The system is a console application, as required by the capstone brief.
2. SQL Server is the source of truth for stations, chargers, drivers, vehicles, reservations, charging sessions, and invoices.
3. MongoDB is used for activity logging only.
4. A vehicle may support multiple connector types. `VehicleConnector` stores this many-to-many mapping.
5. Reservation time ranges must have an end time later than the start time.
6. Only compatible, eligible chargers can be reserved.
7. Invoice amount is based on energy delivered multiplied by the applicable tariff.
8. Wallet settlement is refused if the available balance is insufficient.
9. Removing a station or charger is implemented as logical deactivation where hard deletion could break related records.
10. The application uses the configured local SQL Server and MongoDB instances; hostnames, ports, credentials, and database names may differ by machine.
11. The report period and inclusion rules are determined by the SQL in `sql/reports.sql`.
12. The README should be updated if the implementation or configuration keys change.

## 18. Security and good practices

- Use parameterised SQL queries; do not build SQL statements by concatenating user input.
- Keep credentials in the local settings file and exclude that file from Git.
- Use `Decimal` for money.
- Validate IDs, text, dates, numeric values, and status values.
- Use SQL transactions for multi-table business operations.
- Keep entity classes free from business logic.
- Close cursors and connections appropriately.
- Use a separate test database for integration tests.


---

**Project:** Smart EV Charging Network Manager  
**Database:** SmartEVChargingDB  
**Application:** Python console application with SQL Server and MongoDB