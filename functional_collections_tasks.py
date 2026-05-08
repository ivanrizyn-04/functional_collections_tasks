# Робота з колекціями у функціональному програмуванні

from functools import reduce
from itertools import chain


# ------------------------------------------------------------
# Завдання 1. Перетворення списку (map)
# ------------------------------------------------------------
print("Завдання 1")

numbers = [1, 2, 3, 4, 5]

# Варіант через lambda
squares_lambda = list(map(lambda x: x ** 2, numbers))
doubled_lambda = list(map(lambda x: x * 2, numbers))
strings_lambda = list(map(lambda x: str(x), numbers))

print(squares_lambda)
print(doubled_lambda)
print(strings_lambda)


# Варіант через окремі функції
def square(x):
    return x ** 2


def double(x):
    return x * 2


def to_string(x):
    return str(x)


squares_function = list(map(square, numbers))
doubled_function = list(map(double, numbers))
strings_function = list(map(to_string, numbers))

print(squares_function)
print(doubled_function)
print(strings_function)
print()


# ------------------------------------------------------------
# Завдання 2. Фільтрація (filter)
# ------------------------------------------------------------
print("Завдання 2")

numbers = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10]

even_numbers = list(filter(lambda x: x % 2 == 0, numbers))
greater_than_five = list(filter(lambda x: x > 5, numbers))
multiples_of_three = list(filter(lambda x: x % 3 == 0, numbers))

print(even_numbers)
print(greater_than_five)
print(multiples_of_three)
print()


# ------------------------------------------------------------
# Завдання 3. Агрегація (reduce)
# ------------------------------------------------------------
print("Завдання 3")

numbers = [1, 2, 3, 4, 5]

sum_result = reduce(lambda acc, x: acc + x, numbers)
product_result = reduce(lambda acc, x: acc * x, numbers)
max_result = reduce(lambda acc, x: acc if acc > x else x, numbers)
min_result = reduce(lambda acc, x: acc if acc < x else x, numbers)

print(sum_result)
print(product_result)
print(max_result)
print(min_result)
print()


# ------------------------------------------------------------
# Завдання 4. Map + Filter
# ------------------------------------------------------------
print("Завдання 4")

numbers = [1, 2, 3, 4, 5, 6, 7, 8]

even_squares = list(map(lambda x: x ** 2, filter(lambda x: x % 2 == 0, numbers)))

print(even_squares)
print()


# ------------------------------------------------------------
# Завдання 5. Повний pipeline: filter -> map -> reduce
# ------------------------------------------------------------
print("Завдання 5")

numbers = [1, 2, 3, 4, 5, 6]

pipeline_sum = reduce(
    lambda acc, x: acc + x,
    map(lambda x: x * 10, filter(lambda x: x > 2, numbers))
)

print(pipeline_sum)
print()


# ------------------------------------------------------------
# Завдання 6. Обробка користувачів
# ------------------------------------------------------------
print("Завдання 6")

users = [
    {"name": "Alice", "age": 25},
    {"name": "Bob", "age": 35},
    {"name": "Charlie", "age": 30}
]

names = list(map(lambda user: user["name"], users))
users_older_than_30 = list(filter(lambda user: user["age"] > 30, users))
average_age = reduce(lambda acc, user: acc + user["age"], users, 0) / len(users)

print(names)
print(users_older_than_30)
print(average_age)
print()


# ------------------------------------------------------------
# Завдання 7. Перетворення структури
# ------------------------------------------------------------
print("Завдання 7")

users = [
    {"name": "Alice", "age": 25}
]

formatted_users = list(map(lambda user: f'{user["name"]} ({user["age"]})', users))

print(formatted_users)
print()


# ------------------------------------------------------------
# Завдання 8. Обробка замовлень
# ------------------------------------------------------------
print("Завдання 8")

orders = [
    {"id": 1, "items": [100, 200]},
    {"id": 2, "items": [50, 50, 50]},
]

order_sums = list(map(lambda order: {"id": order["id"], "sum": sum(order["items"])}, orders))
total_orders_sum = reduce(lambda acc, order: acc + sum(order["items"]), orders, 0)
max_order = reduce(
    lambda best, order: order if sum(order["items"]) > sum(best["items"]) else best,
    orders
)

print(order_sums)
print(total_orders_sum)
print(max_order)
print()


# ------------------------------------------------------------
# Завдання 9. Flatten список
# ------------------------------------------------------------
print("Завдання 9")

data = [[1, 2], [3, 4], [5]]

flatten_reduce = reduce(lambda acc, x: acc + x, data)
flatten_itertools = list(chain.from_iterable(data))

print(flatten_reduce)
print(flatten_itertools)
print()


# ------------------------------------------------------------
# Завдання 10. Обробка тексту
# ------------------------------------------------------------
print("Завдання 10")

words = ["apple", "banana", "kiwi"]

upper_words = list(map(lambda word: word.upper(), words))
long_words = list(filter(lambda word: len(word) > 4, words))
total_characters = reduce(lambda acc, word: acc + len(word), words, 0)

print(upper_words)
print(long_words)
print(total_characters)
print()


# ------------------------------------------------------------
# Завдання 11. Аналіз продажів
# ------------------------------------------------------------
print("Завдання 11")

sales = [100, 200, 300, 400]

discounted_sales = list(map(lambda sale: sale * 0.9, sales))
average_check = reduce(lambda acc, sale: acc + sale, sales, 0) / len(sales)
max_purchase = reduce(lambda acc, sale: acc if acc > sale else sale, sales)

print(discounted_sales)
print(average_check)
print(max_purchase)
print()


# ------------------------------------------------------------
# Завдання 12. Обробка даних e-commerce
# ------------------------------------------------------------
print("Завдання 12")

products = [
    {"name": "A", "price": 100},
    {"name": "B", "price": 200},
    {"name": "C", "price": 300}
]

discounted_products = list(
    map(
        lambda product: {
            "name": product["name"],
            "price": product["price"] * 0.8
        },
        products
    )
)

expensive_products = list(filter(lambda product: product["price"] > 150, products))
product_names = list(map(lambda product: product["name"], products))

print(discounted_products)
print(expensive_products)
print(product_names)
print()


# ------------------------------------------------------------
# Завдання 13. Functional Data Processing System
# ------------------------------------------------------------
print("Завдання 13")

transactions = [
    {"id": 1, "amount": 100, "currency": "USD"},
    {"id": 2, "amount": 200, "currency": "EUR"},
    {"id": 3, "amount": 50, "currency": "USD"},
]

USD_TO_UAH = 40


def filter_usd(data):
    return list(filter(lambda transaction: transaction["currency"] == "USD", data))


def convert_to_uah(data):
    return list(
        map(
            lambda transaction: {
                "id": transaction["id"],
                "amount": transaction["amount"] * USD_TO_UAH,
                "currency": "UAH"
            },
            data
        )
    )


def sum_all(data):
    return reduce(lambda acc, transaction: acc + transaction["amount"], data, 0)


def run_pipeline(data, steps):
    return reduce(lambda current_data, step: step(current_data), steps, data)


pipeline_result = run_pipeline(
    transactions,
    [
        filter_usd,
        convert_to_uah,
        sum_all
    ]
)

print(pipeline_result)
