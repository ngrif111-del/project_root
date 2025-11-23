"""
Специальный экстрактор для CMYK изображений
"""
import numpy as np
import os

try:
    from src.utils.cmyk_converter import parse_filename_to_cmyk, cmyk_to_rgb, create_color_from_cmyk
    from src.utils.color_math import rgb_to_hex
    from src.config import config
except ImportError:
    from utils.cmyk_converter import parse_filename_to_cmyk, cmyk_to_rgb, create_color_from_cmyk
    from utils.color_math import rgb_to_hex
    from config import config


def extract_palette_from_cmyk_filename(image_path):
    """
    Извлекает палитру из CMYK изображения на основе имени файла
    """
    filename = os.path.basename(image_path)

    print(f"🎨 Извлекаем CMYK палитру из {filename}...")

    # Парсим CMYK значения из имени файла
    cmyk_values = parse_filename_to_cmyk(filename)

    if cmyk_values is None:
        print(f"❌ Не удалось распарсить CMYK из имени: {filename}")
        return None

    c, m, y, k = cmyk_values

    # Конвертируем в RGB
    r, g, b = cmyk_to_rgb(c, m, y, k)
    hex_color = rgb_to_hex([r, g, b])

    # Для CMYK изображения палитра - это один основной цвет
    # Но мы можем создать гармоничные цвета на его основе
    palette_colors = generate_harmonious_colors(c, m, y, k)

    # Формируем результат
    result = {
        'colors_rgb': [[r, g, b]] + palette_colors,
        'colors_hex': [hex_color] + [rgb_to_hex(color) for color in palette_colors],
        'weights': [0.4] + [0.15] * 4,  # Основной цвет имеет больший вес
        'cmyk_original': [c, m, y, k],
        'rgb_primary': [r, g, b],
        'image_size': [300, 300],  # Стандартный размер ваших изображений
        'n_colors': 5,
        'is_cmyk': True
    }

    print(f"✅ CMYK палитра извлечена: C{c} M{m} Y{y} K{k} → {hex_color}")

    return result


def generate_harmonious_colors(c, m, y, k):
    """
    Генерирует гармоничные цвета на основе основного CMYK цвета
    """
    base_rgb = np.array(cmyk_to_rgb(c, m, y, k))

    harmonious_colors = []

    # 1. Более светлый вариант (+20% яркости)
    lighter = np.clip(base_rgb * 1.2, 0, 255).astype(int)
    harmonious_colors.append(lighter.tolist())

    # 2. Более темный вариант (-20% яркости)
    darker = np.clip(base_rgb * 0.8, 0, 255).astype(int)
    harmonious_colors.append(darker.tolist())

    # 3. Более насыщенный вариант
    saturated = np.clip(base_rgb * 1.1, 0, 255).astype(int)
    harmonious_colors.append(saturated.tolist())

    # 4. Менее насыщенный вариант (ближе к серому)
    desaturated = (base_rgb * 0.7 + np.array([128, 128, 128]) * 0.3).astype(int)
    harmonious_colors.append(desaturated.tolist())

    return harmonious_colors