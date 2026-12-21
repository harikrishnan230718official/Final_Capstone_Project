from decimal import Decimal


class Invoice:

    def __init__(self,
                 invoice_id=None,
                 session_id=None,
                 amount=Decimal("0.00"),
                 invoice_date=None,
                 payment_status="Pending",
                 paid_at=None):

        self._invoice_id = invoice_id
        self._session_id = session_id
        self._amount = Decimal(str(amount))
        self._invoice_date = invoice_date
        self._payment_status = payment_status
        self._paid_at = paid_at

    @property
    def invoice_id(self):
        return self._invoice_id

    @invoice_id.setter
    def invoice_id(self, value):
        self._invoice_id = value

    @property
    def session_id(self):
        return self._session_id

    @session_id.setter
    def session_id(self, value):
        self._session_id = value

    @property
    def amount(self):
        return self._amount

    @amount.setter
    def amount(self, value):
        self._amount = Decimal(str(value))

    @property
    def invoice_date(self):
        return self._invoice_date

    @invoice_date.setter
    def invoice_date(self, value):
        self._invoice_date = value

    @property
    def payment_status(self):
        return self._payment_status

    @payment_status.setter
    def payment_status(self, value):
        self._payment_status = value

    @property
    def paid_at(self):
        return self._paid_at

    @paid_at.setter
    def paid_at(self, value):
        self._paid_at = value