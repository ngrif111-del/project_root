import sys
sys.path.append('src')

from analysis.advanced_color_analysis import ColorDatabase

# Проверяем базу данных
db = ColorDatabase()

if db.df is not None and not db.df.empty:
    print(f"✅ База данных УСПЕШНО загружена!")
    print(f"📊 Записей: {len(db.df)}")
    print(f"📋 Колонки: {list(db.df.columns)}")
    
    # Проверяем能找到 ли цвета
    test_color = db.find_color_by_cmyk(0, 0, 5, 80)  # Ваш первый обработанный цвет
    if test_color is not None:
        print(f"🔍 Тестовый цвет найден: C0 M0 Y5 K80")
        print(f"   RGB: ({test_color['rgb_r']}, {test_color['rgb_g']}, {test_color['rgb_b']})")
        print(f"   Семейство: {test_color['color_family']}")
    else:
        print("❌ Тестовый цвет не найден в базе")
else:
    print("❌ База данных не загружена")