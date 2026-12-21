from decimal import Decimal


class Driver:

    def __init__(self,
                 driver_id=None,
                 first_name="",
                 last_name="",
                 email="",
                 phone="",
                 wallet_balance=Decimal("0.00"),
                 registered_date=None):

        self._driver_id = driver_id
        self._first_name = first_name
        self._last_name = last_name
        self._email = email
        self._phone = phone
        self._wallet_balance = Decimal(str(wallet_balance))
        self._registered_date = registered_date

    @property
    def driver_id(self):
        return self._driver_id

    @driver_id.setter
    def driver_id(self, value):
        self._driver_id = value

    @property
    def first_name(self):
        return self._first_name

    @first_name.setter
    def first_name(self, value):
        self._first_name = value

    @property
    def last_name(self):
        return self._last_name

    @last_name.setter
    def last_name(self, value):
        self._last_name = value

    @property
    def email(self):
        return self._email

    @email.setter
    def email(self, value):
        self._email = value

    @property
    def phone(self):
        return self._phone

    @phone.setter
    def phone(self, value):
        self._phone = value

    @property
    def wallet_balance(self):
        return self._wallet_balance

    @wallet_balance.setter
    def wallet_balance(self, value):
        self._wallet_balance = Decimal(str(value))

    @property
    def registered_date(self):
        return self._registered_date

    @registered_date.setter
    def registered_date(self, value):
        self._registered_date = value