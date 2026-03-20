try:
    a = float(input("Введіть перше число: "))
    b = float(input("Введіть друге число: "))
    result = a / b
    print("Результат:", result)
except ValueError:
    print("Помилка: введено не число")
except ZeroDivisionError:
    print("Помилка: ділення на нуль")
finally:
    print("Операцію завершено")