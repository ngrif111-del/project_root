"""
Расширенная аналитика с использованием данных из Excel - ИСПРАВЛЕННАЯ ВЕРСИЯ
"""
import pandas as pd
import os
import numpy as np


def convert_numpy_types(obj):
    """
    Конвертирует NumPy типы и другие несериализуемые объекты в нативные Python типы
    """
    # Обрабатываем булевы значения
    if isinstance(obj, (bool, np.bool_)):
        return bool(obj)

    # Обрабатываем числовые типы
    if isinstance(obj, (np.integer, np.int64, np.int32)):
        return int(obj)
    elif isinstance(obj, (np.floating, np.float64, np.float32)):
        return float(obj)

    # Обрабатываем массивы и серии
    elif isinstance(obj, np.ndarray):
        return obj.tolist()
    elif isinstance(obj, pd.Series):
        return obj.tolist()

    # Рекурсивно обрабатываем словари и списки
    elif isinstance(obj, dict):
        return {key: convert_numpy_types(value) for key, value in obj.items()}
    elif isinstance(obj, list):
        return [convert_numpy_types(item) for item in obj]

    # Все остальное оставляем как есть
    else:
        return obj


class ColorDatabase:
    def __init__(self, db_path="data/processed/color_database.csv"):
        self.db_path = db_path
        self.df = None
        self._load_database()

    def _load_database(self):
        """Загружает базу данных цветов"""
        if os.path.exists(self.db_path):
            self.df = pd.read_csv(self.db_path, encoding='utf-8')
            print(f"📊 Загружено {len(self.df)} цветов из базы данных")
        else:
            print("❌ База данных цветов не найдена")
            self.df = pd.DataFrame()

    def find_color_by_cmyk(self, c, m, y, k):
        """
        Находит цвет в базе данных по CMYK значениям
        """
        if self.df is None or self.df.empty:
            return None

        mask = (
                (self.df['c_original'] == c) &
                (self.df['m_original'] == m) &
                (self.df['y_original'] == y) &
                (self.df['k_original'] == k)
        )

        result = self.df[mask]
        return result.iloc[0] if not result.empty else None

    def get_color_analysis(self, c, m, y, k):
        """
        Возвращает полный анализ цвета из базы данных
        """
        color_data = self.find_color_by_cmyk(c, m, y, k)

        if color_data is None:
            return None

        # Конвертируем все NumPy типы в нативные Python типы
        analysis = {
            'cmyk': [c, m, y, k],
            'rgb': [
                convert_numpy_types(color_data['rgb_r']),
                convert_numpy_types(color_data['rgb_g']),
                convert_numpy_types(color_data['rgb_b'])
            ],
            'lab': [
                convert_numpy_types(color_data['lab_l']),
                convert_numpy_types(color_data['lab_a']),
                convert_numpy_types(color_data['lab_b'])
            ],
            'hsl': {
                'hue': convert_numpy_types(color_data['hue']),
                'saturation': convert_numpy_types(color_data['saturation']),
                'lightness': convert_numpy_types(color_data['lightness'])
            },
            'chroma': convert_numpy_types(color_data['chroma']),
            'neutrality': convert_numpy_types(color_data['neutrality']),
            'color_family': convert_numpy_types(color_data['color_family']),
            'color_group_6': convert_numpy_types(color_data['color_group_6']),
            'color_group_12': convert_numpy_types(color_data['color_group_12']),
            'visual_weight': convert_numpy_types(color_data['visual_weight']),
            'saturation_zone': convert_numpy_types(color_data['saturation_zone']),
            'total_ink': convert_numpy_types(color_data['total_ink']),
            'is_printable': convert_numpy_types(color_data['is_printable']),
            'palette': convert_numpy_types(color_data['palette'])
        }

        return analysis


def enhance_palette_with_database(palette_data, color_db):
    """
    Улучшает данные палитры информацией из базы данных
    """
    if 'cmyk_original' not in palette_data:
        return palette_data

    c, m, y, k = palette_data['cmyk_original']

    # Получаем анализ основного цвета из базы данных
    primary_analysis = color_db.get_color_analysis(c, m, y, k)

    if primary_analysis:
        palette_data['database_analysis'] = {
            'primary_color': primary_analysis,
            'color_family': primary_analysis['color_family'],
            'printability': primary_analysis['is_printable'],
            'visual_weight': primary_analysis['visual_weight'],
            'saturation_zone': primary_analysis['saturation_zone']
        }

    return palette_data


def generate_technical_description(palette_data):
    """
    Генерирует техническое описание на основе данных из базы
    """
    if 'database_analysis' not in palette_data:
        return "Технический анализ недоступен"

    db_data = palette_data['database_analysis']['primary_color']

    description_parts = []

    # Цветовое семейство
    family = db_data['color_family']
    description_parts.append(f"Цветовое семейство: {family}")

    # Насыщенность
    saturation_zone = palette_data['database_analysis']['saturation_zone']
    description_parts.append(f"Зона насыщенности: {saturation_zone}")

    # Визуальный вес
    visual_weight = db_data['visual_weight']
    description_parts.append(f"Визуальный вес: {visual_weight}")

    # Печатаемость
    printable = "Да" if db_data['is_printable'] else "Нет"
    description_parts.append(f"Пригоден для печати: {printable}")

    # Общее количество чернил
    total_ink = db_data['total_ink']
    description_parts.append(f"Общий объем чернил: {total_ink}%")

    return ". ".join(description_parts)