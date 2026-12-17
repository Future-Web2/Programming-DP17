# Импортируем исходные товары и все функции модуля аналитики.
from data import products
from analytics import *


print("=== TezBozor report ===")

# Сортируем товары по цене и показываем только названия.
print("1. By price:", names(sort_by_price(products)))

# Берём три товара с наивысшим рейтингом.
print("2. Top 3 rated:", names(top_rated(products)))

# Фильтруем товары, которые ещё есть на складе.
print("3. In stock:", names(in_stock(products)))

# Выбираем товары категории drinks.
print("4. Drinks:", names(by_category(products, "drinks")))

# Считаем скидку 10% для молочной категории.
print("5. 10% discount:", discounted(by_category(products, "dairy"), 10))

# Находим словари самых дорогого и дешёвого товаров по ключу name.
print("6. Most expensive:", most_expensive(products)["name"], "| Cheapest:", cheapest(products)["name"])

# Цена каждого товара умножается на складской остаток.
print("7. Stock value:", stock_value(products), "UZS")

# Для первых четырёх товаров назначаем метку cheap или expensive.
print("8. Labels:", list(map(lambda p: (p["name"], price_label(p["price"])), products[:4])))

# Показываем товары с остатком от 1 до 9 единиц.
print("9. Low stock:", names(low_stock(products)))

# Сортируем по категории, а внутри категории по цене.
print("10. Category, then price:", names(sort_by_category_then_price(products)))
