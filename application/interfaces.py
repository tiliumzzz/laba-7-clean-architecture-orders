from abc import ABC, abstractmethod
from typing import Optional
from domain.order import Order
from domain.money import Money


class OrderRepository(ABC):
    """Интерфейс репозитория заказов"""

    @abstractmethod
    def get_by_id(self, order_id: str) -> Optional[Order]:
        """Найти заказ по ID"""
        pass

    @abstractmethod
    def save(self, order: Order) -> None:
        """Сохранить заказ"""
        pass


class PaymentGateway(ABC):
    """Интерфейс платёжного шлюза"""

    @abstractmethod
    def charge(self, order_id: str, amount: Money) -> bool:
        """
        Выполнить платёж

        Returns:
            bool: True если платёж успешен, False в случае ошибки
        """
        pass