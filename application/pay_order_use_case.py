from typing import Dict, Any
from domain.order import Order
from domain.money import Money
from .interfaces import OrderRepository, PaymentGateway


class PayOrderUseCase:
    """Use Case для оплаты заказа"""

    def __init__(
            self,
            order_repository: OrderRepository,
            payment_gateway: PaymentGateway
    ):
        self.order_repository = order_repository
        self.payment_gateway = payment_gateway

    def execute(self, order_id: str) -> Dict[str, Any]:
        """
        Выполнить оплату заказа

        Args:
            order_id: ID заказа для оплаты

        Returns:
            Dict с результатом операции

        Raises:
            ValueError: если заказ не найден или не может быть оплачен
        """
        # 1. Загружаем заказ
        order = self.order_repository.get_by_id(order_id)
        if not order:
            raise ValueError(f"Order {order_id} not found")

        # 2. Выполняем доменную операцию оплаты
        order.pay()

        # 3. Вызываем платёжный шлюз
        amount_to_pay = order.total_amount()
        payment_success = self.payment_gateway.charge(order_id, amount_to_pay)

        if not payment_success:
            # В реальной системе здесь была бы компенсирующая транзакция
            raise ValueError("Payment failed")

        # 4. Сохраняем обновлённый заказ
        self.order_repository.save(order)

        # 5. Возвращаем результат
        return {
            "success": True,
            "order_id": order.id,
            "status": order.status.value,
            "amount_paid": float(amount_to_pay.amount),
            "currency": amount_to_pay.currency,
            "paid_at": order.paid_at.isoformat() if order.paid_at else None,
        }