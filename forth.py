from datetime import datetime

now = datetime.now()
print("Сейчас:", now)

# Формат для имени файла
formatted = now.strftime("%Y-%m-%d_%H-%M")
print("Форматированная дата:", formatted)

# Можно использовать для переименования
filename = f"report_{formatted}.txt"
print("Новое имя:", filename)

