
from dao.base_service import *
from dao.interfaces import IDriverService
from entity.driver import Driver


class DriverService(BaseService, IDriverService):

    def validate(self, item):
        item.first_name = text(item.first_name)
        item.last_name = text(item.last_name)
        item.email = text(item.email)
        item.phone = text(item.phone)
        item.wallet_balance = number(item.wallet_balance, zero=True)

    def add_driver(self, item):
        self.validate(item)

        with self.transaction() as c:

            c.execute(
                "INSERT INTO Driver "
                "(FirstName, LastName, Email, Phone, WalletBalance) "
                "OUTPUT INSERTED.DriverID "
                "VALUES (?, ?, ?, ?, ?)",
                item.first_name,
                item.last_name,
                item.email,
                item.phone,
                item.wallet_balance
            )

            result = c.fetchone()
            record_id = result[0]

        item.driver_id = record_id

        self.log("ADD_DRIVER", record_id)

        return item

    def get_all_drivers(self):
        query = "SELECT * FROM Driver ORDER BY DriverID"

        result = self.rows(query)

        drivers = []

        for row in result:
            driver = Driver(*row)
            drivers.append(driver)

        return drivers

    def recharge_wallet(self, driver_id, amount):
        driver_id = identifier(driver_id)
        amount = number(amount)

        with self.transaction() as c:

            c.execute(
                "SELECT DriverID FROM Driver "
                "WITH (UPDLOCK, HOLDLOCK) "
                "WHERE DriverID = ?",
                driver_id
            )

            result = c.fetchone()

            if result is None:
                raise RecordNotFoundException("Driver not found")

            c.execute(
                "UPDATE Driver "
                "SET WalletBalance = WalletBalance + ? "
                "WHERE DriverID = ?",
                amount,
                driver_id
            )

        self.log(
            "RECHARGE_WALLET",
            driver_id,
            "Driver " + str(driver_id),
            amount=str(amount)
        )

        return True
