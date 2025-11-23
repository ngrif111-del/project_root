"""
Конфигурация проекта - все настройки в одном месте
"""


class Config:
    # Настройки экстракции палитр
    PALETTE_SIZE = 5  # Количество цветов в палитре
    MAX_IMAGE_SIZE = 800  # Максимальный размер изображения для обработки
    RANDOM_SEED = 42  # Для воспроизводимости

    # Настройки кластеризации
    KMEANS_MAX_ITER = 300
    KMEANS_TOL = 1e-4

    # Пороги валидации
    MIN_COLOR_DISTANCE = 10.0  # Минимальное расстояние ΔE между цветами
    MIN_COLOR_WEIGHT = 0.05  # Минимальный вес цвета в палитре

    # Пути
    INPUT_IMAGE_DIR = "data/input/images"
    PROCESSED_DIR = "data/processed"
    EXPORT_DIR = "data/exported"


# Глобальный конфиг
config = Config()