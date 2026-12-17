
# Сортируем словари по значению поля "price".
def sort_by_price(products):
    return sorted(products, key=lambda product: product["price"])

# Сортируем по рейтингу от большего к меньшему и выбираем первые n товаров.
def top_rated(products, n=3):
    return sorted(products, key=lambda product: product["rating"], reverse=True)[:n]

# filter оставляет только товары, остаток которых больше нуля.
def in_stock(products):
    return list(filter(lambda product: product["stock"] > 0, products))

# Лямбда сравнивает категорию товара с переданным значением.
def by_category(products, category):
    return list(filter(lambda product: product["category"] == category, products))

# map преобразует каждый словарь в его название.
def names(products):
    return list(map(lambda product: product["name"], products))

# Для каждого товара создаём пару (название, цена со скидкой).
def discounted(products, percent):
    return list(map(lambda product: (product["name"], product["price"] * (100 - percent) // 100), products))

# max и min находят весь словарь товара с нужной границей цены.
def most_expensive(products):
    return max(products, key=lambda product: product["price"])


def cheapest(products):
    return min(products, key=lambda product: product["price"])

# Каждую цену умножаем на остаток, затем sum складывает все стоимости.
def stock_value(products):
    return sum(map(lambda product: product["price"] * product["stock"], products))


# Лямбда присвоена переменной и выбирает текстовую метку цены.
price_label = lambda price: "cheap" if price < 30000 else "expensive"


# Оставляем товары со складским остатком от 1 до limit - 1.
def low_stock(products, limit=10):
    return list(filter(lambda product: 0 < product["stock"] < limit, products))


# Кортеж служит составным ключом: сначала категория, затем цена.
def sort_by_category_then_price(products):
    return sorted(products, key=lambda product: (product["category"], product["price"]))