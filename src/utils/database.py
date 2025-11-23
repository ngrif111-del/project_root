"""
Простая база данных для кэширования результатов
"""
import json
import os
import hashlib


class PaletteDatabase:
    def __init__(self, db_path="data/processed/palette_db.json"):
        self.db_path = db_path
        self._ensure_db_exists()

    def _ensure_db_exists(self):
        """Создает файл БД если его нет"""
        os.makedirs(os.path.dirname(self.db_path), exist_ok=True)
        if not os.path.exists(self.db_path):
            with open(self.db_path, 'w', encoding='utf-8') as f:
                json.dump({}, f, indent=2)

    def _get_image_hash(self, image_path):
        """Создает хэш изображения для использования как ключ"""
        stat = os.stat(image_path)
        # Используем размер и время изменения для хэша
        content = f"{stat.st_size}_{stat.st_mtime}"
        return hashlib.md5(content.encode()).hexdigest()

    def get_cached_result(self, image_path):
        """Получает кэшированный результат если есть"""
        image_hash = self._get_image_hash(image_path)

        with open(self.db_path, 'r', encoding='utf-8') as f:
            db = json.load(f)

        return db.get(image_hash)

    def save_result(self, image_path, result):
        """Сохраняет результат в кэш"""
        image_hash = self._get_image_hash(image_path)

        with open(self.db_path, 'r', encoding='utf-8') as f:
            db = json.load(f)

        db[image_hash] = {
            'image_path': image_path,
            'result': result,
            'timestamp': os.path.getmtime(image_path)
        }

        with open(self.db_path, 'w', encoding='utf-8') as f:
            json.dump(db, f, indent=2, ensure_ascii=False)

    def is_cached(self, image_path):
        """Проверяет есть ли изображение в кэше"""
        return self.get_cached_result(image_path) is not None