numbers = [10, 20, 30, 40, 50]

try:
    index = int(input("Введіть індекс: "))
    print("Елемент:", numbers[index])
except ValueError:
    print("Помилка: індекс має бути числом")
except IndexError:
    print("Помилка: індекс поза межами списку")
finally:
    print("Операцію завершено")