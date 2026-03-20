try:
    answer = input("Підключитися? (так/ні): ")
    
    if answer == "так":
        print("Підключення успішне")
    else:
        raise ConnectionError("Помилка підключення")

except ConnectionError:
    print("Не вдалося підключитися до сервера")
finally:
    print("Спробу завершено")