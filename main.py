import os
import shutil
import logging
from pathlib import Path


# Словарь для маршрутов: {откуда: куда}
DIR_MAP = {
    "kaz": "kaz1",
    "rus": "rus1"
}

BASE_DIR = Path(__file__).resolve().parent
LOG_FILE = BASE_DIR / "file_process.log"

logging.basicConfig(
    filename=LOG_FILE,
    level=logging.INFO,
    format="%(asctime)s - %(levelname)s - %(message)s",
    encoding="utf-8"
)



def process_directory(src_dir: Path, dst_dir: Path):
    src_dir = Path(src_dir)
    dst_dir = Path(dst_dir)
    dst_dir.mkdir(exist_ok=True)

    # Определяем начальный номер
    files = sorted([f for f in src_dir.iterdir() if f.is_file()])
    if not files:
        return

    # Проверяем, есть ли эталонный файл (самый маленький номер)
    start_num = 1
    numeric_files = [f for f in files if f.stem.isdigit()]
    if numeric_files:
        max_num = max(int(f.stem) for f in numeric_files)
        start_num = max_num + 1

    # Создаём эталонный файл
    etalon_file = src_dir / f"{str(start_num).zfill(4)}.txt"
    etalon_file.touch()
    files = sorted([f for f in src_dir.iterdir() if f.is_file()])

    # Переименовываем остальные файлы по порядку
    current_num = start_num + 1
    for f in files:
        if f == etalon_file:
            continue
        new_name = f"{str(current_num).zfill(4)}{f.suffix}"
        new_path = dst_dir / new_name
        shutil.move(str(f), new_path)
        log(f"Файл {f.name} → {new_name}")
        current_num += 1

    # Переносим эталонный файл тоже
    shutil.move(str(etalon_file), dst_dir / etalon_file.name)
    log(f"Эталонный файл {etalon_file.name} перенесён")

    # Создаём новый пустой эталонный файл для продолжения
    new_etalon = src_dir / f"{str(current_num).zfill(4)}.txt"
    new_etalon.touch()
    log(f"Создан новый эталонный файл {new_etalon.name} в {src_dir.name}")

def log(message: str):
    with open(LOG_FILE, "a", encoding="utf-8") as f:
        f.write(message + "\n")
    print(message)

if __name__ == "__main__":
    for src, dst in DIR_MAP.items():
        process_directory(BASE_DIR / src, BASE_DIR / dst)
