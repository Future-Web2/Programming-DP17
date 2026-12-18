
def sort_by_price(products):
    return sorted(products, key=lambda product: product["price"])

def top_rated(products, n=3):
    return sorted(products, key=lambda product: product["rating"], reverse=True)[:n]

def in_stock(products):
    return list(filter(lambda product: product["stock"] > 0, products))

def by_category(products, category):
    return list(filter(lambda product: product["category"] == category, products))

def names(products):
    return list(map(lambda product: product["name"], products))

def discounted(products, percent):
    return list(map(lambda product: (product["name"], product["price"] * (100 - percent) // 100), products))

def most_expensive(products):
    return max(products, key=lambda product: product["price"])


def cheapest(products):
    return min(products, key=lambda product: product["price"])

def stock_value(products):
    return sum(map(lambda product: product["price"] * product["stock"], products))


price_label = lambda price: "cheap" if price < 30000 else "expensive"


def low_stock(products, limit=10):
    return list(filter(lambda product: 0 < product["stock"] < limit, products))


def sort_by_category_then_price(products):
    return sorted(products, key=lambda product: (product["category"], product["price"]))