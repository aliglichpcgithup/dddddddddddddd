import hashlib
import os
import subprocess
from utils.logger import get_logger

logger = get_logger("Checker")

def verify_file_hash(file_path, expected_hash):
    """Проверка целостности файла через SHA-1."""
    if not os.path.exists(file_path):
        return False
    
    sha1 = hashlib.sha1()
    with open(file_path, 'rb') as f:
        while True:
            data = f.read(65536)
            if not data:
                break
            sha1.update(data)
    
    return sha1.hexdigest() == expected_hash

def check_java():
    """Проверка установленной версии Java в системе."""
    try:
        # Пытаемся получить версию Java
        result = subprocess.run(["java", "-version"], 
                               capture_output=True, 
                               text=True, 
                               check=True)
        logger.info("Java обнаружена в системе.")
        return True
    except (subprocess.CalledProcessError, FileNotFoundError):
        logger.error("Java не найдена. Требуется Java 21 для Minecraft 1.21.x")
        return False

def clean_cache(base_dir):
    """Очистка временных файлов и кэша загрузок."""
    target_dirs = ['temp', 'bin']
    for d in target_dirs:
        full_path = os.path.join(base_dir, d)
        if os.path.exists(full_path):
            try:
                import shutil
                shutil.rmtree(full_path)
                logger.info(f"Кэш {d} успешно очищен.")
            except Exception as e:
                logger.error(f"Ошибка при очистке {d}: {e}")