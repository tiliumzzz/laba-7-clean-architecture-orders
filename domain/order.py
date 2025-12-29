from dataclasses import dataclass, field
from datetime import datetime
from typing import List, Optional
from decimal import Decimal
from .money import Money
from .order_status import OrderStatus


@dataclass
class OrderLine:
    """Строка заказа (часть агрегата Order)"""
    product_id: str
    product_name: str
    price: Money
    quantity: int

    def total(self) -> Money:
        return self.price * self.quantity

    def __post_init__(self):
        if self.quantity <= 0:
            raise ValueError("Quantity must be positive")


@dataclass
class Order:
    """Агрегат Заказ"""
    id: str
    customer_id: str
    lines: List[OrderLine] = field(default_factory=list)
    status: OrderStatus = OrderStatus.PENDING
    created_at: datetime = field(default_factory=datetime.now)
    paid_at: Optional[datetime] = None

    def add_line(self, line: OrderLine) -> None:
        """Добавить строку в заказ"""
        if self.status == OrderStatus.PAID:
            raise ValueError("Cannot modify paid order")
        self.lines.append(line)

    def remove_line(self, product_id: str) -> None:
        """Удалить строку из заказа"""
        if self.status == OrderStatus.PAID:
            raise ValueError("Cannot modify paid order")
        self.lines = [line for line in self.lines if line.product_id != product_id]

    def total_amount(self) -> Money:
        """Рассчитать общую сумму заказа"""
        if not self.lines:
            return Money(Decimal('0'))

        total = Money(Decimal('0'))
        for line in self.lines:
            total = total + line.total()
        return total

    def pay(self) -> None:
        """Оплатить заказ"""
        # Инвариант 1: нельзя оплатить пустой заказ
        if not self.lines:
            raise ValueError("Cannot pay empty order")

        # Инвариант 2: нельзя оплатить заказ повторно
        if self.status == OrderStatus.PAID:
            raise ValueError("Order is already paid")

        self.status = OrderStatus.PAID
        self.paid_at = datetime.now()

    def __repr__(self):
        return f"Order(id={self.id}, status={self.status.value}, total={self.total_amount()})"