"""
Валидация качества палитр
"""
import numpy as np
from src.utils.color_math import calculate_color_distance


def validate_palette_quality(palette_data):
    """
    Проверяет качество палитры по различным критериям
    """
    colors_rgb = np.array(palette_data['colors_rgb'])
    weights = np.array(palette_data['weights'])

    validation_results = {
        'is_valid': True,
        'warnings': [],
        'errors': [],
        'scores': {}
    }

    # 1. Проверка минимального расстояния между цветами
    min_distance = float('inf')
    for i in range(len(colors_rgb)):
        for j in range(i + 1, len(colors_rgb)):
            distance = calculate_color_distance(colors_rgb[i], colors_rgb[j])
            min_distance = min(min_distance, distance)

    validation_results['scores']['min_color_distance'] = min_distance
    if min_distance < 30:
        validation_results['warnings'].append(
            f"Слишком близкие цвета в палитре (минимальное расстояние: {min_distance:.1f})"
        )

    # 2. Проверка распределения весов
    weight_std = np.std(weights)
    validation_results['scores']['weight_balance'] = weight_std
    if weight_std > 0.3:
        validation_results['warnings'].append(
            f"Несбалансированное распределение весов (std: {weight_std:.3f})"
        )

    # 3. Проверка на монотонность (все цвета очень похожи)
    color_variance = np.var(colors_rgb, axis=0).mean()
    validation_results['scores']['color_variance'] = color_variance
    if color_variance < 1000:
        validation_results['warnings'].append(
            f"Палитра может быть слишком монотонной (дисперсия: {color_variance:.1f})"
        )

    # 4. Проверка минимального веса
    min_weight = np.min(weights)
    validation_results['scores']['min_weight'] = min_weight
    if min_weight < 0.05:
        validation_results['warnings'].append(
            f"Слишком маленький вес у некоторых цветов ({min_weight:.1%})"
        )

    # Если есть ошибки - помечаем как невалидную
    if validation_results['errors']:
        validation_results['is_valid'] = False

    return validation_results