import pytest
from decimal import Decimal
from domain.order import Order, OrderLine, OrderStatus
from domain.money import Money
from application.pay_order_use_case import PayOrderUseCase
from infrastructure.repositories import InMemoryOrderRepository
from infrastructure.payment_gateway import FakePaymentGateway


def create_test_order(order_id: str = "order-123") -> Order:
    """Создать тестовый заказ"""
    order = Order(id=order_id, customer_id="customer-1")

    order.add_line(OrderLine(
        product_id="prod-1",
        product_name="Laptop",
        price=Money(Decimal("999.99")),
        quantity=1
    ))

    order.add_line(OrderLine(
        product_id="prod-2",
        product_name="Mouse",
        price=Money(Decimal("29.99")),
        quantity=2
    ))

    return order


class TestPayOrderUseCase:
    """Тесты для Use Case оплаты заказа"""

    def setup_method(self):
        """Настройка перед каждым тестом"""
        self.repository = InMemoryOrderRepository()
        self.payment_gateway = FakePaymentGateway()
        self.use_case = PayOrderUseCase(self.repository, self.payment_gateway)

    def test_successful_payment(self):
        """Успешная оплата корректного заказа"""
        # Arrange
        order = create_test_order()
        self.repository.save(order)

        # Act
        result = self.use_case.execute(order.id)

        # Assert
        assert result["success"] is True
        assert result["order_id"] == order.id
        assert result["status"] == OrderStatus.PAID.value
        assert result["amount_paid"] == 1059.97  # 999.99 + (29.99 * 2)
        assert order.status == OrderStatus.PAID
        assert order.paid_at is not None
        assert self.payment_gateway.get_charges_count() == 1

    def test_cannot_pay_empty_order(self):
        """Ошибка при оплате пустого заказа"""
        # Arrange
        order = Order(id="empty-order", customer_id="customer-1")
        self.repository.save(order)

        # Act & Assert
        with pytest.raises(ValueError, match="Cannot pay empty order"):
            self.use_case.execute(order.id)

        assert order.status == OrderStatus.PENDING
        assert self.payment_gateway.get_charges_count() == 0

    def test_cannot_pay_already_paid_order(self):
        """Ошибка при повторной оплате"""
        # Arrange
        order = create_test_order()
        order.pay()  # Оплачиваем первый раз
        self.repository.save(order)

        # Act & Assert
        with pytest.raises(ValueError, match="Order is already paid"):
            self.use_case.execute(order.id)

        assert self.payment_gateway.get_charges_count() == 0

    def test_cannot_modify_paid_order(self):
        """Невозможность изменения заказа после оплаты"""
        # Arrange
        order = create_test_order()
        order.pay()

        # Act & Assert
        with pytest.raises(ValueError, match="Cannot modify paid order"):
            order.add_line(OrderLine(
                product_id="prod-3",
                product_name="Keyboard",
                price=Money(Decimal("79.99")),
                quantity=1
            ))

    def test_correct_total_calculation(self):
        """Корректный расчёт итоговой суммы"""
        # Arrange
        order = create_test_order()

        # Act
        total = order.total_amount()

        # Assert
        assert total.amount == Decimal("1059.97")
        assert total.currency == "USD"

    def test_order_not_found(self):
        """Ошибка если заказ не найден"""
        # Act & Assert
        with pytest.raises(ValueError, match="Order not-found-id not found"):
            self.use_case.execute("not-found-id")

        assert self.payment_gateway.get_charges_count() == 0


if __name__ == "__main__":
    # Запуск тестов через pytest
    pytest.main([__file__, "-v"])