nums = list(range(1, 11))
even_nums = [x for x in nums if x % 2 == 0]
print(f"1. Исходный список: {nums}")
print(f"   Чётные числа (comprehension): {even_nums}\n")

user = {
    "Хлеб": 50,
    "Молоко": 80,
    "Сыр": 300
}
user["Молоко"] = 90  
print("2. Словарь товаров:")
for key, value in user.items():
    print(f"   {key}: {value} руб.")
print()

tags_list = ["python", "flask", "python", "django", "flask"]
tags = set(tags_list)
print(f"3. Исходный список с дублями: {tags_list}")
print(f"   Множество (дубликаты удалены): {tags}")
print(f"   Есть ли 'python' в множестве? {'python' in tags}\n")

point = (10, 20)
print(f"4. Кортеж координат: {point}")
try:
    point[0] = 15  
except TypeError as e:
    print(f"   Ошибка при изменении кортежа (TypeError): {e}")
print()
print("5. Сравнение цикла и comprehension (квадраты чисел):")
squares_for = []
for x in range(1, 6):
    squares_for.append(x ** 2)
print(f"   Через цикл for: {squares_for}")
squares_comp = [x ** 2 for x in range(1, 6)]
print(f"   Через comprehension: {squares_comp}")
print("   Результат одинаковый, но comprehension короче и читаемее.\n")
assert isinstance(nums, list)
assert isinstance(user, dict)
assert isinstance(tags, set)
assert isinstance(point, tuple)
print("OK")
