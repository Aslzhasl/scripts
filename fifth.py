import logging

# Настроим логирование в файл
logging.basicConfig(filename="log.txt", level=logging.INFO)

logging.info("Скрипт стартанул")
logging.warning("Это предупреждение")
logging.error("Произошла ошибка")

print("Логи записаны в log.txt")
