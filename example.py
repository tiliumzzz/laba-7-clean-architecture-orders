#!/usr/bin/env python3
"""Пример использования системы"""

from decimal import Decimal
from domain.order import Order, OrderLine, OrderStatus
from domain.money import Money
from application.pay_order_use_case import PayOrderUseCase
from infrastructure.repositories import InMemoryOrderRepository
from infrastructure.payment_gateway import FakePaymentGateway


def main():
    print("=== Демонстрация Clean Architecture для заказов ===\n")

    # 1. Создаём доменные объекты
    print("1. Создаём заказ...")
    order = Order(id="order-001", customer_id="customer-123")

    order.add_line(OrderLine(
        product_id="laptop-1",
        product_name="MacBook Pro",
        price=Money(Decimal("1499.99")),
        quantity=1
    ))

    order.add_line(OrderLine(
        product_id="mouse-1",
        product_name="Magic Mouse",
        price=Money(Decimal("99.99")),
        quantity=2
    ))

    print(f"   Заказ создан: {order}")
    print(f"   Итого к оплате: {order.total_amount()}\n")

    # 2. Инициализируем зависимости
    print("2. Инициализируем зависимости...")
    repository = InMemoryOrderRepository()
    payment_gateway = FakePaymentGateway()
    use_case = PayOrderUseCase(repository, payment_gateway)

    # 3. Сохраняем заказ
    repository.save(order)
    print(f"   Заказ сохранён в репозитории\n")

    # 4. Оплачиваем заказ
    print("3. Оплачиваем заказ...")
    try:
        result = use_case.execute("order-001")
        print(f"   [OK] Оплата успешна!")
        print(f"   - Статус: {result['status']}")
        print(f"   - Сумма: {result['amount_paid']:.2f} {result['currency']}")
        print(f"   - Время оплаты: {result['paid_at']}")
    except ValueError as e:
        print(f"   [ERROR] Ошибка: {e}")

    print("\n=== Проверяем инварианты ===")

    # 5. Проверяем инварианты
    print("\n4. Пытаемся изменить оплаченный заказ...")
    try:
        order.add_line(OrderLine(
            product_id="keyboard-1",
            product_name="Magic Keyboard",
            price=Money(Decimal("199.99")),
            quantity=1
        ))
        print("   [ERROR] Заказ изменён после оплаты!")
    except ValueError as e:
        print(f"   [OK] Корректно: {e}")

    print("\n5. Пытаемся оплатить повторно...")
    try:
        use_case.execute("order-001")
        print("   [ERROR] Повторная оплата прошла!")
    except ValueError as e:
        print(f"   [OK] Корректно: {e}")

    print("\n=== Все проверки завершены ===")


if __name__ == "__main__":
    main()