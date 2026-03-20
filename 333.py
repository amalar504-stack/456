try:
    data = input("Введіть продажі через пробіл: ")
    numbers = list(map(float, data.split()))
    print("Сума продажів:", sum(numbers))
except ValueError:
    print("Помилка: некоректні дані")
finally:
    print("Обробку завершено")