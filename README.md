# TezBozor Lambda Analytics

Учебный модуль продуктовой аналитики магазина TezBozor. Программа анализирует цену, рейтинг, остатки, категории и стоимость товаров на складе.

## Автор

- ФИО: `Yusufbek`
- Группа: `26-101`

## Запуск

```bash
python main.py
```

## Структура проекта

- `data.py` — исходный список товаров;
- `analytics.py` — функции анализа;
- `main.py` — вывод отчёта;
- `README.md` — описание проекта;
- `.gitignore` — исключённые локальные файлы.

## Использованные темы

- лямбда-функции `lambda`;
- сортировка `sorted`;
- фильтрация `filter`;
- преобразование `map`;
- поиск границ `max` и `min`;
- суммирование `sum`.

## Результат работы

```text
=== TezBozor report ===
1. By price: ['Bread', 'Milk', 'Sugar', 'Apple', 'Juice', 'Banana', 'Rice', 'Tea', 'Cheese', 'Honey']
2. Top 3 rated: ['Bread', 'Honey', 'Cheese']
3. In stock: ['Apple', 'Bread', 'Rice', 'Milk', 'Cheese', 'Tea', 'Honey', 'Juice']
4. Drinks: ['Tea', 'Juice']
5. 10% discount: [('Milk', 12600), ('Cheese', 85500)]
6. Most expensive: Honey | Cheapest: Bread
7. Stock value: 5931000 UZS
8. Labels: [('Apple', 'cheap'), ('Banana', 'cheap'), ('Bread', 'cheap'), ('Rice', 'expensive')]
9. Low stock: ['Cheese', 'Honey', 'Juice']
10. Category, then price: ['Bread', 'Milk', 'Cheese', 'Juice', 'Tea', 'Apple', 'Banana', 'Sugar', 'Rice', 'Honey']
```
