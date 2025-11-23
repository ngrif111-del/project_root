"""
Генерация PNG с палитрами
"""
import numpy as np
from PIL import Image, ImageDraw, ImageFont
import os

try:
    from src.config import config
except ImportError:
    from config import config


def create_palette_image(palette_data, output_path=None, size=(800, 200)):
    """
    Создает изображение с палитрой цветов
    """
    colors_hex = palette_data['colors_hex']
    weights = palette_data['weights']

    # Создаем изображение
    img = Image.new('RGB', size, color='white')
    draw = ImageDraw.Draw(img)

    # Расчет размеров блоков
    total_width = size[0]
    block_widths = [int(total_width * weight) for weight in weights]

    # Корректируем последний блок чтобы заполнить всю ширину
    if sum(block_widths) < total_width:
        block_widths[-1] += total_width - sum(block_widths)

    # Рисуем цветные блоки
    x = 0
    for i, (color_hex, width) in enumerate(zip(colors_hex, block_widths)):
        # Конвертируем HEX в RGB
        color_rgb = tuple(int(color_hex[i:i + 2], 16) for i in (1, 3, 5))

        # Рисуем прямоугольник
        draw.rectangle([x, 0, x + width, size[1]], fill=color_rgb)

        # Подписываем цвет (если блок достаточно широкий)
        if width > 60:
            try:
                font = ImageFont.load_default()
                text_color = 'white' if sum(color_rgb) < 384 else 'black'
                text = f"{color_hex}\n{weights[i]:.1%}"

                # Простая центровка текста
                text_x = x + width // 2
                text_y = size[1] // 2

                # Рисуем текст
                draw.text((text_x - 20, text_y - 10), text, fill=text_color, font=font)
            except:
                pass  # Если не получилось нарисовать текст - не страшно

        x += width

    # Сохраняем
    if output_path:
        os.makedirs(os.path.dirname(output_path), exist_ok=True)
        img.save(output_path, 'PNG')
        print(f"💾 Палитра сохранена: {output_path}")

    return img


def export_palette_visualization(palette_data, image_name, output_dir="data/exported/palettes_png"):
    """
    Экспортирует визуализацию палитры
    """
    os.makedirs(output_dir, exist_ok=True)
    output_path = os.path.join(output_dir, f"palette_{os.path.splitext(image_name)[0]}.png")

    return create_palette_image(palette_data, output_path)