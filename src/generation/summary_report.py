"""
Сводный отчет по всем обработанным палитрам
"""
import json
import os
import pandas as pd
from datetime import datetime


def generate_summary_report(output_dir="data/exported"):
    """
    Создает сводный отчет по всем обработанным палитрам
    """
    json_dir = os.path.join(output_dir, "palettes_json")

    if not os.path.exists(json_dir):
        print("❌ Нет данных для отчета")
        return None

    # Собираем все JSON файлы
    palette_files = [f for f in os.listdir(json_dir) if f.endswith('.json')]

    print(f"📊 Анализируем {len(palette_files)} палитр...")

    summary = {
        'generated_date': datetime.now().isoformat(),
        'total_palettes': len(palette_files),
        'statistics': {
            'valid_palettes': 0,
            'warm_palettes': 0,
            'cool_palettes': 0,
            'balanced_palettes': 0,
            'high_contrast_palettes': 0,
            'medium_contrast_palettes': 0,
            'low_contrast_palettes': 0,
            'printable_palettes': 0,
            'non_printable_palettes': 0
        },
        'color_families': {},
        'saturation_zones': {},
        'top_colors': []
    }

    # Анализируем каждую палитру
    for palette_file in palette_files:
        try:
            with open(os.path.join(json_dir, palette_file), 'r', encoding='utf-8') as f:
                data = json.load(f)

            # Статистика валидации
            if data['validation']['is_valid']:
                summary['statistics']['valid_palettes'] += 1

            # Статистика температуры
            temp = data['analysis']['color_temperature']['dominant']
            if temp == 'warm':
                summary['statistics']['warm_palettes'] += 1
            elif temp == 'cool':
                summary['statistics']['cool_palettes'] += 1
            else:
                summary['statistics']['balanced_palettes'] += 1

            # Статистика контраста
            contrast_desc = data['descriptions']['contrast_description']
            if 'высококонтрастная' in contrast_desc:
                summary['statistics']['high_contrast_palettes'] += 1
            elif 'умеренная' in contrast_desc or 'сбалансированная' in contrast_desc:
                summary['statistics']['medium_contrast_palettes'] += 1
            else:
                summary['statistics']['low_contrast_palettes'] += 1

            # Технический анализ (если есть)
            if 'technical_analysis' in data:
                tech = data['technical_analysis']

                # Печатаемость
                if tech['printability']:
                    summary['statistics']['printable_palettes'] += 1
                else:
                    summary['statistics']['non_printable_palettes'] += 1

                # Цветовые семейства
                family = tech['color_family']
                summary['color_families'][family] = summary['color_families'].get(family, 0) + 1

                # Зоны насыщенности
                zone = tech['saturation_zone']
                summary['saturation_zones'][zone] = summary['saturation_zones'].get(zone, 0) + 1

            # Собираем основные цвета для топа
            main_color = data['palette']['colors_hex'][0]
            summary['top_colors'].append(main_color)

        except Exception as e:
            print(f"⚠️  Ошибка анализа {palette_file}: {e}")
            continue

    # Находим самые популярные цвета
    from collections import Counter
    color_counts = Counter(summary['top_colors'])
    summary['most_common_colors'] = color_counts.most_common(10)

    # Сохраняем отчет
    report_path = os.path.join(output_dir, "summary_report.json")
    with open(report_path, 'w', encoding='utf-8') as f:
        json.dump(summary, f, indent=2, ensure_ascii=False)

    # Выводим краткую статистику
    print_summary_stats(summary)

    return summary


def print_summary_stats(summary):
    """Выводит красивую статистику"""
    stats = summary['statistics']
    total = summary['total_palettes']

    print("\n" + "=" * 50)
    print("📊 СВОДНЫЙ ОТЧЕТ ПО ПАЛИТРАМ")
    print("=" * 50)
    print(f"🎨 Всего обработано палитр: {total}")
    print(f"✅ Валидных палитр: {stats['valid_palettes']} ({stats['valid_palettes'] / total * 100:.1f}%)")

    print(f"\n🌡️  ТЕМПЕРАТУРА:")
    print(f"   🔥 Теплые: {stats['warm_palettes']} ({stats['warm_palettes'] / total * 100:.1f}%)")
    print(f"   ❄️  Холодные: {stats['cool_palettes']} ({stats['cool_palettes'] / total * 100:.1f}%)")
    print(f"   ⚖️  Сбалансированные: {stats['balanced_palettes']} ({stats['balanced_palettes'] / total * 100:.1f}%)")

    print(f"\n🎭 КОНТРАСТНОСТЬ:")
    print(f"   🔥 Высокая: {stats['high_contrast_palettes']} ({stats['high_contrast_palettes'] / total * 100:.1f}%)")
    print(f"   🔸 Средняя: {stats['medium_contrast_palettes']} ({stats['medium_contrast_palettes'] / total * 100:.1f}%)")
    print(f"   🔹 Низкая: {stats['low_contrast_palettes']} ({stats['low_contrast_palettes'] / total * 100:.1f}%)")

    if 'color_families' in summary and summary['color_families']:
        print(f"\n🎨 ЦВЕТОВЫЕ СЕМЕЙСТВА:")
        for family, count in sorted(summary['color_families'].items(), key=lambda x: x[1], reverse=True)[:5]:
            print(f"   {family}: {count} ({count / total * 100:.1f}%)")

    if 'saturation_zones' in summary and summary['saturation_zones']:
        print(f"\n📈 ЗОНЫ НАСЫЩЕННОСТИ:")
        for zone, count in sorted(summary['saturation_zones'].items(), key=lambda x: x[1], reverse=True):
            print(f"   {zone}: {count} ({count / total * 100:.1f}%)")

    if 'most_common_colors' in summary:
        print(f"\n🏆 ТОП-5 САМЫХ ЧАСТЫХ ЦВЕТОВ:")
        for color, count in summary['most_common_colors'][:5]:
            print(f"   {color}: {count} раз")

    print(f"\n💾 Полный отчет сохранен: data/exported/summary_report.json")


# Для быстрого запуска
if __name__ == "__main__":
    generate_summary_report()