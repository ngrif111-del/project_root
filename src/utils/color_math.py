"""
Расширенные математические операции с цветами
"""
import numpy as np
from PIL import ImageColor
from sklearn.metrics.pairwise import euclidean_distances


def rgb_to_hex(rgb):
    """Конвертирует RGB в HEX"""
    return '#{:02x}{:02x}{:02x}'.format(int(rgb[0]), int(rgb[1]), int(rgb[2]))


def hex_to_rgb(hex_color):
    """Конвертирует HEX в RGB"""
    return ImageColor.getcolor(hex_color, "RGB")


def normalize_colors(colors):
    """Нормализует цвета к диапазону 0-1"""
    return colors / 255.0


def denormalize_colors(colors):
    """Возвращает цвета к диапазону 0-255"""
    return (colors * 255).astype(int)


def rgb_to_lab(rgb):
    """
    Конвертирует RGB в LAB цветовое пространство
    Упрощенная версия - для точной нужна библиотека colormath
    """
    # Конвертируем RGB в линейный RGB
    rgb_linear = np.where(rgb > 0.04045, ((rgb + 0.055) / 1.055) ** 2.4, rgb / 12.92)

    # Матрица преобразования в XYZ
    matrix = np.array([
        [0.4124564, 0.3575761, 0.1804375],
        [0.2126729, 0.7151522, 0.0721750],
        [0.0193339, 0.1191920, 0.9503041]
    ])

    xyz = np.dot(rgb_linear, matrix.T)

    # Нормализуем относительно D65 illuminant
    xyz = xyz / np.array([0.95047, 1.0, 1.08883])

    # Конвертируем в LAB
    xyz = np.where(xyz > 0.008856, xyz ** (1 / 3), (7.787 * xyz) + (16 / 116))

    l = np.maximum(0, (116 * xyz[:, 1]) - 16)
    a = 500 * (xyz[:, 0] - xyz[:, 1])
    b = 200 * (xyz[:, 1] - xyz[:, 2])

    return np.column_stack([l, a, b])


def calculate_contrast(color1, color2):
    """
    Вычисляет контраст между двумя цветами (WCAG)
    """
    # Простая формула яркости
    luminance1 = 0.299 * color1[0] + 0.587 * color1[1] + 0.114 * color1[2]
    luminance2 = 0.299 * color2[0] + 0.587 * color2[1] + 0.114 * color2[2]

    # Контрастное соотношение
    lighter = max(luminance1, luminance2)
    darker = min(luminance1, luminance2)

    return (lighter + 0.05) / (darker + 0.05)


def calculate_color_distance(color1, color2):
    """
    Вычисляет расстояние между цветами (ΔE)
    """
    return np.sqrt(np.sum((color1 - color2) ** 2))


def get_color_temperature(rgb):
    """
    Определяет температуру цвета (теплый/холодный)
    """
    r, g, b = rgb
    if r > b and r > g:
        return "warm"
    elif b > r and b > g:
        return "cool"
    else:
        return "neutral"