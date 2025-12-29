\# Clean Architecture: Система обработки заказов

## Порядок выполнения работы
### 1.Domain: Реализовать доменную модель заказа
#### Требования к модели:
##### 1.Order -- сущность
##### 2.OrderLine -- часть агрегата
##### 3.Money -- value object
##### 4.OrderStatus -- перечисление или набор констант
#### Инварианты:
##### 1.Нельзя оплатить пустой заказ
##### 2.Нельзя оплатить заказ повторно
##### 3.После оплаты нельзя менять строки заказа
##### 4.Итоговая сумма равна сумме строк

### 2.Application: реализовать use-case PayOrderUseCase, который:
#### a)Загружает заказ через OrderRepository
#### b)Выполняет доменную операцию оплаты
#### c)Вызывает платеж через PaymentGateway
#### d)Сохраняет заказ
#### e)Возвращает результат оплаты
### 3.Интерфейсы: Определить интерфейсы:
#### OrderRepository
##### get_by_id(order_id)
##### save(order)
#### PaymentGateway
##### charge(order_id,money)
### 4.Infrastructure: реализовать как минимум(Реальная БД не требуется):
#### a)InMemoryORderRepository
#### b)FakePaymentGateway
### 5.Тесты: Добавить тесты, проверяющие:
#### a)Успешную оплату корректного заказа
#### b)Ошибку при оплате пустого заказа
#### c)Ошибку при повторной оплате
#### d)Невозможность изменения заказа после оплаты
##### e)Корректный расчет итоговой суммы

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

py -m pytest tests/ -v

