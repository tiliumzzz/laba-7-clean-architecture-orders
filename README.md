\# Clean Architecture: Система обработки заказов



\## Структура проекта

clean-architecture-orders/

├── domain/ # Доменный слой

│ ├── init.py

│ ├── order.py # Агрегат Order

│ ├── order\_line.py # OrderLine (часть агрегата)

│ └── money.py # Value Object Money

├── application/ # Слой приложения

│ ├── init.py

│ ├── pay\_order\_use\_case.py # Use Case оплаты

│ └── interfaces.py # Интерфейсы

├── infrastructure/ # Слой инфраструктуры

│ ├── init.py

│ ├── repositories.py # InMemoryOrderRepository

│ └── payment\_gateway.py # FakePaymentGateway

├── tests/ # Тесты

│ ├── init.py

│ └── test\_pay\_order\_use\_case.py

├── requirements.txt # Зависимости

└── README.md # Документация




\## Доменная модель



\### Order (Агрегат)

\- `id: str` - уникальный идентификатор

\- `customer\_id: str` - ID клиента

\- `lines: List\[OrderLine]` - строки заказа

\- `status: OrderStatus` - статус (PENDING/PAID/CANCELLED)

\- `total\_amount() -> Money` - расчёт суммы



\### Инварианты:

1\. Нельзя оплатить пустой заказ

2\. Нельзя оплатить заказ повторно

3\. После оплаты нельзя менять строки заказа

4\. Итоговая сумма равна сумме строк



\## Use Case: PayOrderUseCase



\### Алгоритм:

1\. Загрузить заказ через OrderRepository

2\. Вызвать доменную операцию `order.pay()`

3\. Выполнить платёж через PaymentGateway

4\. Сохранить обновлённый заказ

5\. Вернуть результат



\## Запуск тестов



```bash

\# Установите зависимости

pip install pytest



\# Запустите тесты

python -m pytest tests/ -v

