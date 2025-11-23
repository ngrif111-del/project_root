"""
Главный модуль экстракции палитр с улучшенной обработкой ошибок
"""
import numpy as np
import os
from .clustering import extract_palette_kmeans, sort_palette_by_luminance

try:
    from src.utils.image_ops import load_image, prepare_for_clustering
    from src.utils.color_math import denormalize_colors, rgb_to_hex
    from src.config import config
except ImportError:
    from utils.image_ops import load_image, prepare_for_clustering
    from utils.color_math import denormalize_colors, rgb_to_hex
    from config import config


def extract_palette(image_path, n_colors=None):
    """
    Главная функция: извлекает палитру из изображения
    с улучшенной обработкой ошибок
    """
    if n_colors is None:
        n_colors = config.PALETTE_SIZE

    print(f"🎨 Извлекаем палитру из {os.path.basename(image_path)}...")

    try:
        # 1. Загружаем изображение
        image = load_image(image_path, config.MAX_IMAGE_SIZE)
        if image is None:
            print(f"❌ Не удалось загрузить изображение: {image_path}")
            return None

        # 2. Показываем информацию
        from src.utils.image_ops import show_image_info
        show_image_info(image, os.path.basename(image_path))

        # 3. Подготавливаем для кластеризации
        pixels = prepare_for_clustering(image)

        # 4. Извлекаем палитру
        colors, weights = extract_palette_kmeans(pixels, n_colors)

        # 5. Денормализуем цвета
        colors_denormalized = denormalize_colors(colors)

        # 6. Сортируем по яркости
        colors_sorted, weights_sorted = sort_palette_by_luminance(colors_denormalized, weights)

        # 7. Конвертируем в HEX
        hex_colors = [rgb_to_hex(color) for color in colors_sorted]

        # 8. Формируем результат
        result = {
            'colors_rgb': colors_sorted.tolist(),
            'colors_hex': hex_colors,
            'weights': weights_sorted.tolist(),
            'image_size': image.shape[:2],
            'n_colors': len(colors_sorted),
            'original_colors': n_colors
        }

        print(f"✅ Палитра извлечена: {len(colors_sorted)} цветов")
        for i, (hex_color, weight) in enumerate(zip(hex_colors, weights_sorted)):
            print(f"   {i + 1}. {hex_color} ({weight:.1%})")

        return result

    except Exception as e:
        print(f"❌ Критическая ошибка при извлечении палитры: {e}")
        import traceback
        traceback.print_exc()
        return None