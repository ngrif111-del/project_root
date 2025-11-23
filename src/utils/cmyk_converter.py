"""
Правильное преобразование CMYK в RGB
"""
import numpy as np


def cmyk_to_rgb(c, m, y, k):
    """
    Конвертирует CMYK значения в RGB
    c, m, y, k: значения от 0 до 100
    возвращает: r, g, b от 0 до 255
    """
    # Нормализуем к 0-1
    c = c / 100.0
    m = m / 100.0
    y = y / 100.0
    k = k / 100.0

    # Конвертация CMYK -> RGB
    r = 255 * (1 - c) * (1 - k)
    g = 255 * (1 - m) * (1 - k)
    b = 255 * (1 - y) * (1 - k)

    return int(round(r)), int(round(g)), int(round(b))


def parse_filename_to_cmyk(filename):
    """
    Парсит имя файла формата 'C20_M00_Y30_K80.png' в CMYK значения
    """
    try:
        # Убираем расширение и разбиваем по '_'
        name_without_ext = filename.replace('.png', '')
        parts = name_without_ext.split('_')

        c = int(parts[0][1:])  # Берем число после 'C'
        m = int(parts[1][1:])  # Берем число после 'M'
        y = int(parts[2][1:])  # Берем число после 'Y'
        k = int(parts[3][1:])  # Берем число после 'K'

        return c, m, y, k
    except:
        return None


def create_color_from_cmyk(c, m, y, k, size=300):
    """
    Создает изображение с цветом на основе CMYK значений
    """
    r, g, b = cmyk_to_rgb(c, m, y, k)

    # Создаем одноцветное изображение
    image = np.full((size, size, 3), [r, g, b], dtype=np.uint8)

    return image