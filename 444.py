try:
    num = float(input("Введіть число: "))
    
    if num < 0:
        raise Exception("Не можна обчислити квадратний корінь від'ємного числа")
    
    result = num ** 0.5
    print("Корінь:", result)

except ValueError:
    print("Помилка: введено не число")
except Exception as e:
    print("Помилка:", e)
finally:
    print("Обчислення завершено")