from dao.base_service import *
from entity.invoice import Invoice


def calculate_amount(energy, tariff):
    return (number(energy, zero=True, places=3)*number(tariff)).quantize(Decimal('0.01'), rounding=ROUND_HALF_UP)


def check_balance(balance, amount):
    if balance < amount:
        raise InsufficientBalanceException('Insufficient wallet balance')


class InvoiceService(BaseService):
    def get_all_invoices(self):
        return [Invoice(*r) for r in self.rows('SELECT * FROM Invoice ORDER BY InvoiceID')]

    def get_invoice(self, invoice_id):
        with self.transaction() as c:
            return Invoice(*required(c, 'SELECT * FROM Invoice WHERE InvoiceID=?', identifier(invoice_id)))
