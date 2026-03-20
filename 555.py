try:
    data = input("Введіть товар (назва, ціна, кількість): ")
    name, price, quantity = data.split(",")
    
    price = float(price)
    quantity = int(quantity)
    
    print("Товар:", name)
    print("Ціна:", price)
    print("Кількість:", quantity)
except ValueError:
    print("Помилка: неправильний формат даних")
finally:
    print("Парсинг завершено")