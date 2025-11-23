"""
Экспорт палитр в JSON - исправленная версия
"""
import json
import os
from datetime import datetime


def export_enhanced_palette_to_json(palette_data, analysis_results, validation_results,
                                    image_info, color_db, output_dir="data/exported/palettes_json"):
    """
    Экспортирует палитру с расширенными данными из базы
    """
    # Улучшаем палитру данными из базы
    try:
        from src.analysis.advanced_color_analysis import enhance_palette_with_database, generate_technical_description
        enhanced_palette = enhance_palette_with_database(palette_data, color_db)
    except ImportError:
        from analysis.advanced_color_analysis import enhance_palette_with_database, generate_technical_description
        enhanced_palette = enhance_palette_with_database(palette_data, color_db)

    # Базовая структура
    export_data = {
        'metadata': {
            'export_date': datetime.now().isoformat(),
            'version': '2.0',
            'image_source': image_info['filename'],
            'image_size': image_info.get('size', 'unknown'),
            'palette_size': len(palette_data['colors_rgb']),
            'cmyk_original': palette_data.get('cmyk_original', [])
        },
        'palette': {
            'colors_hex': palette_data['colors_hex'],
            'colors_rgb': palette_data['colors_rgb'],
            'weights': palette_data['weights'],
            'lab_colors': analysis_results.get('lab_colors', [])
        },
        'analysis': {
            'brightness': {
                'mean': analysis_results.get('brightness_mean', 0),
                'std': analysis_results.get('brightness_std', 0)
            },
            'color_temperature': {
                'dominant': analysis_results.get('dominant_temperature', 'unknown'),
                'warm_count': analysis_results.get('warm_count', 0),
                'cool_count': analysis_results.get('cool_count', 0),
                'neutral_count': analysis_results.get('neutral_count', 0)
            },
            'harmonies': analysis_results.get('harmonies', {}),
            'contrast_matrix': analysis_results.get('contrast_matrix', [])
        },
        'validation': validation_results,
        'descriptions': {
            'temperature_description': generate_temperature_description(analysis_results),
            'harmony_description': generate_harmony_description(analysis_results),
            'contrast_description': generate_contrast_description(analysis_results),
            'palette_summary': generate_palette_summary(palette_data, analysis_results)
        }
    }

    # Добавляем расширенные данные из базы
    if enhanced_palette and 'database_analysis' in enhanced_palette:
        export_data['technical_analysis'] = enhanced_palette['database_analysis']
        export_data['descriptions']['technical_description'] = generate_technical_description(enhanced_palette)

    # Сохраняем в файл
    os.makedirs(output_dir, exist_ok=True)
    filename = f"palette_{os.path.splitext(image_info['filename'])[0]}.json"
    output_path = os.path.join(output_dir, filename)

    with open(output_path, 'w', encoding='utf-8') as f:
        json.dump(export_data, f, indent=2, ensure_ascii=False)

    print(f"💾 Улучшенный JSON экспортирован: {output_path}")
    return output_path


# Остальные функции оставляем как были
def generate_temperature_description(analysis):
    """Генерирует описание температуры палитры"""
    temp = analysis.get('dominant_temperature', 'balanced')
    warm_count = analysis.get('warm_count', 0)
    cool_count = analysis.get('cool_count', 0)

    descriptions = {
        'warm': [
            "Теплая энергичная палитра",
            "Уютные теплые тона",
            "Солнечная цветовая гамма"
        ],
        'cool': [
            "Холодная свежая палитра",
            "Спокойные холодные оттенки",
            "Прохладная цветовая гамма"
        ],
        'balanced': [
            "Сбалансированная температура",
            "Гармония теплых и холодных тонов",
            "Уравновешенная палитра"
        ]
    }

    import random
    base_desc = descriptions.get(temp, descriptions['balanced'])[0]

    if temp == 'warm':
        return f"{base_desc} с {warm_count} теплыми акцентами"
    elif temp == 'cool':
        return f"{base_desc} с {cool_count} холодными оттенками"
    else:
        return f"{base_desc} ({warm_count} теплых, {cool_count} холодных)"


def generate_harmony_description(analysis):
    """Генерирует описание гармоний"""
    harmonies = analysis.get('harmonies', {})
    comp_pairs = len(harmonies.get('complementary_pairs', []))
    analog_groups = len(harmonies.get('analogous_groups', []))

    if comp_pairs > 0 and analog_groups > 0:
        return "Динамичная палитра с контрастными и плавными переходами"
    elif comp_pairs > 0:
        return "Выразительная контрастная гармония"
    elif analog_groups > 0:
        return "Плавная аналогичная гармония"
    else:
        return "Сбалансированное цветовое сочетание"


def generate_contrast_description(analysis):
    """Генерирует описание контраста"""
    contrast_matrix = analysis.get('contrast_matrix', [])
    if not contrast_matrix:
        return "Умеренная контрастность"

    # Находим максимальный контраст
    max_contrast = max([max(row) for row in contrast_matrix if row])

    if max_contrast > 7:
        return "Яркая высококонтрастная палитра"
    elif max_contrast > 4:
        return "Сбалансированная контрастность"
    else:
        return "Мягкая низкоконтрастная гамма"


def generate_palette_summary(palette, analysis):
    """Генерирует общее описание палитры"""
    temp_desc = generate_temperature_description(analysis)
    harmony_desc = generate_harmony_description(analysis)
    contrast_desc = generate_contrast_description(analysis)

    return f"{temp_desc}. {harmony_desc}. {contrast_desc}."


# Добавляем функцию для обычного экспорта (без базы данных)
def export_palette_to_json(palette_data, analysis_results, validation_results,
                           image_info, output_dir="data/exported/palettes_json"):
    """
    Стандартный экспорт палитры в JSON (без расширенных данных базы)
    """
    export_data = {
        'metadata': {
            'export_date': datetime.now().isoformat(),
            'version': '1.0',
            'image_source': image_info['filename'],
            'image_size': image_info.get('size', 'unknown'),
            'palette_size': len(palette_data['colors_rgb'])
        },
        'palette': {
            'colors_hex': palette_data['colors_hex'],
            'colors_rgb': palette_data['colors_rgb'],
            'weights': palette_data['weights'],
            'lab_colors': analysis_results.get('lab_colors', [])
        },
        'analysis': {
            'brightness': {
                'mean': analysis_results.get('brightness_mean', 0),
                'std': analysis_results.get('brightness_std', 0)
            },
            'color_temperature': {
                'dominant': analysis_results.get('dominant_temperature', 'unknown'),
                'warm_count': analysis_results.get('warm_count', 0),
                'cool_count': analysis_results.get('cool_count', 0),
                'neutral_count': analysis_results.get('neutral_count', 0)
            },
            'harmonies': analysis_results.get('harmonies', {}),
            'contrast_matrix': analysis_results.get('contrast_matrix', [])
        },
        'validation': validation_results,
        'descriptions': {
            'temperature_description': generate_temperature_description(analysis_results),
            'harmony_description': generate_harmony_description(analysis_results),
            'contrast_description': generate_contrast_description(analysis_results),
            'palette_summary': generate_palette_summary(palette_data, analysis_results)
        }
    }

    # Сохраняем в файл
    os.makedirs(output_dir, exist_ok=True)
    filename = f"palette_{os.path.splitext(image_info['filename'])[0]}.json"
    output_path = os.path.join(output_dir, filename)

    with open(output_path, 'w', encoding='utf-8') as f:
        json.dump(export_data, f, indent=2, ensure_ascii=False)

    print(f"💾 JSON экспортирован: {output_path}")
    return output_path