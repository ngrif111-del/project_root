"""
Кластеризация для извлечения палитр с обработкой монохромных изображений
"""
import numpy as np
from sklearn.cluster import KMeans

try:
    from src.config import config
except ImportError:
    from config import config


def extract_palette_kmeans(pixels, n_colors=5):
    """
    Извлекает палитру используя K-Means кластеризацию
    с защитой от монохромных изображений
    """
    # Проверяем разнообразие цветов в изображении
    unique_colors = np.unique(pixels, axis=0)

    # Если уникальных цветов меньше чем нужно кластеров - адаптируемся
    actual_n_colors = min(len(unique_colors), n_colors)

    if actual_n_colors < n_colors:
        print(f"⚠️  Изображение содержит только {actual_n_colors} уникальных цветов (запрошено {n_colors})")

    # Настройка K-Means
    kmeans = KMeans(
        n_clusters=actual_n_colors,
        random_state=config.RANDOM_SEED,
        max_iter=config.KMEANS_MAX_ITER,
        tol=config.KMEANS_TOL
    )

    # Обучаем модель
    kmeans.fit(pixels)

    # Получаем центры кластеров (цвета)
    palette_colors = kmeans.cluster_centers_

    # Считаем веса (размеры кластеров)
    labels = kmeans.labels_
    unique, counts = np.unique(labels, return_counts=True)
    weights = counts / len(labels)

    # Если получили меньше цветов чем нужно - дополняем
    if len(palette_colors) < n_colors:
        palette_colors, weights = augment_palette(palette_colors, weights, n_colors)

    return palette_colors, weights


def augment_palette(colors, weights, target_size):
    """
    Дополняет палитру до нужного размера вариациями существующих цветов
    """
    current_size = len(colors)
    if current_size >= target_size:
        return colors, weights

    print(f"🔄 Дополняем палитру с {current_size} до {target_size} цветов")

    augmented_colors = colors.copy()
    augmented_weights = weights.copy()

    # Создаем вариации цветов
    for i in range(target_size - current_size):
        base_color = colors[i % current_size]

        # Создаем небольшие вариации
        variation = base_color + np.random.normal(0, 0.05, 3)
        variation = np.clip(variation, 0, 1)  # Ограничиваем диапазон

        augmented_colors = np.vstack([augmented_colors, variation])
        augmented_weights = np.append(augmented_weights, weights[i % current_size] * 0.1)

    # Нормализуем веса
    augmented_weights = augmented_weights / augmented_weights.sum()

    return augmented_colors, augmented_weights


def sort_palette_by_luminance(colors, weights):
    """
    Сортирует палитру по яркости (от темного к светлому)
    с защитой от ошибок индексации
    """
    if len(colors) == 0:
        return colors, weights

    # Простая формула яркости
    luminances = np.dot(colors, [0.299, 0.587, 0.114])

    # Сортируем по яркости
    sorted_indices = np.argsort(luminances)

    # Безопасное индексирование
    colors_sorted = colors[sorted_indices]

    # Убеждаемся что weights имеет правильную длину
    if len(weights) == len(colors):
        weights_sorted = weights[sorted_indices]
    else:
        # Если весов меньше - создаем равномерные
        weights_sorted = np.ones(len(colors)) / len(colors)

    return colors_sorted, weights_sorted