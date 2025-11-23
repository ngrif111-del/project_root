"""
Операции с изображениями
"""
import cv2
import numpy as np
from PIL import Image

# Убираем относительный импорт, используем абсолютный
try:
    from src.utils.color_math import normalize_colors
except ImportError:
    # Альтернатива для случаев когда запускаем напрямую
    from color_math import normalize_colors


def load_image(image_path, max_size=None):
    """
    Загружает и подготавливает изображение
    """
    try:
        # Загружаем через OpenCV
        image = cv2.imread(image_path)
        if image is None:
            raise ValueError(f"Не удалось загрузить изображение: {image_path}")

        # Конвертируем BGR в RGB
        image = cv2.cvtColor(image, cv2.COLOR_BGR2RGB)

        # Ресайз если нужно
        if max_size and max(image.shape[:2]) > max_size:
            h, w = image.shape[:2]
            scale = max_size / max(h, w)
            new_size = (int(w * scale), int(h * scale))
            image = cv2.resize(image, new_size, interpolation=cv2.INTER_AREA)

        return image
    except Exception as e:
        print(f"❌ Ошибка загрузки изображения {image_path}: {e}")
        return None


def prepare_for_clustering(image):
    """
    Подготавливает изображение для кластеризации
    """
    # Преобразуем в 2D массив пикселей
    pixels = image.reshape(-1, 3)

    # Нормализуем цвета
    pixels_normalized = normalize_colors(pixels)

    return pixels_normalized


def show_image_info(image, name="Изображение"):
    """
    Показывает информацию об изображении
    """
    if image is not None:
        print(f"📊 {name}:")
        print(f"   Размер: {image.shape[1]}x{image.shape[0]}")
        print(f"   Каналы: {image.shape[2]}")
        print(f"   Тип: {image.dtype}")
        print(f"   Диапазон: {image.min()} - {image.max()}")
        return True
    return False


# Для тестирования модуля
if __name__ == "__main__":
    print("✅ Модуль image_ops загружен успешно")