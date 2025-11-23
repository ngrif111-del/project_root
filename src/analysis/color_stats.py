"""
Аналитика цветов и палитр
"""
import numpy as np
from src.utils.color_math import rgb_to_lab, calculate_contrast, calculate_color_distance, get_color_temperature


def analyze_palette_colors(colors_rgb):
    """
    Анализирует цвета палитры
    """
    colors_array = np.array(colors_rgb)

    # Базовые статистики
    analysis = {
        'brightness_mean': np.mean(colors_array.mean(axis=1)),
        'brightness_std': np.std(colors_array.mean(axis=1)),
        'saturation_mean': np.mean(colors_array.std(axis=1)),
        'color_variance': np.var(colors_array, axis=0).tolist()
    }

    # LAB анализ
    colors_normalized = colors_array / 255.0
    lab_colors = rgb_to_lab(colors_normalized)
    analysis['lab_colors'] = lab_colors.tolist()

    # Температура цветов
    temperatures = [get_color_temperature(color) for color in colors_array]
    analysis['color_temperatures'] = temperatures
    analysis['warm_count'] = temperatures.count('warm')
    analysis['cool_count'] = temperatures.count('cool')
    analysis['neutral_count'] = temperatures.count('neutral')

    # Доминирующая температура
    if analysis['warm_count'] > analysis['cool_count']:
        analysis['dominant_temperature'] = 'warm'
    elif analysis['cool_count'] > analysis['warm_count']:
        analysis['dominant_temperature'] = 'cool'
    else:
        analysis['dominant_temperature'] = 'balanced'

    return analysis


def calculate_palette_harmonies(colors_rgb):
    """
    Вычисляет цветовые гармонии
    """
    colors_array = np.array(colors_rgb)

    harmonies = {
        'complementary_pairs': [],
        'analogous_groups': [],
        'triadic_groups': []
    }

    # Поиск комплементарных пар (противоположных по кругу)
    for i, color1 in enumerate(colors_array):
        for j, color2 in enumerate(colors_array[i + 1:], i + 1):
            contrast = calculate_contrast(color1, color2)
            if contrast > 4.0:  # Высокий контраст
                harmonies['complementary_pairs'].append((i, j, float(contrast)))

    # Аналогичные цвета (близкие по тону)
    hues = colors_array.mean(axis=1)
    for i, hue1 in enumerate(hues):
        analogous = []
        for j, hue2 in enumerate(hues):
            if i != j and abs(hue1 - hue2) < 30:  # Близкие оттенки
                analogous.append(j)
        if len(analogous) >= 2:
            harmonies['analogous_groups'].append([i] + analogous)

    return harmonies


def calculate_color_contrasts(colors_rgb):
    """
    Вычисляет матрицу контрастов между всеми цветами
    """
    colors_array = np.array(colors_rgb)
    n_colors = len(colors_array)

    contrast_matrix = np.zeros((n_colors, n_colors))

    for i in range(n_colors):
        for j in range(n_colors):
            if i != j:
                contrast = calculate_contrast(colors_array[i], colors_array[j])
                contrast_matrix[i][j] = contrast

    return contrast_matrix.tolist()