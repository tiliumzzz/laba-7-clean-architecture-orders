from domain.money import Money
from application.interfaces import PaymentGateway


class FakePaymentGateway(PaymentGateway):
    """Fake реализация платёжного шлюза"""

    def __init__(self, always_succeed: bool = True):
        self.always_succeed = always_succeed
        self.charges_log = []

    def charge(self, order_id: str, amount: Money) -> bool:
        """Имитация платежа"""
        self.charges_log.append({
            "order_id": order_id,
            "amount": amount,
            "timestamp": "2024-01-01T00:00:00"
        })

        # В реальной системе здесь был бы вызов внешнего API
        return self.always_succeed

    def get_charges_count(self) -> int:
        """Количество выполненных платежей"""
        return len(self.charges_log)