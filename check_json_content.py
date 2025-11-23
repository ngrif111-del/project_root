import json
import os

def check_json_content():
    """Проверяем содержимое JSON файла"""
    json_file = "data/exported/palettes_json/palette_C00_M00_Y05_K80.json"
    
    if os.path.exists(json_file):
        with open(json_file, 'r', encoding='utf-8') as f:
            data = json.load(f)
        
        print("📄 СОДЕРЖИМОЕ JSON:")
        print(f"📁 Источник: {data['metadata']['image_source']}")
        print(f"🎨 Исходный CMYK: {data['metadata']['cmyk_original']}")
        print(f"🌈 Основной RGB: {data['palette']['colors_rgb'][0]}")
        print(f"🎯 Основной HEX: {data['palette']['colors_hex'][0]}")
        print(f"⚖️ Веса: {data['palette']['weights']}")
        
        if 'technical_analysis' in data:
            print(f"👨‍🔬 Технический анализ:")
            print(f"   Семейство: {data['technical_analysis']['color_family']}")
            print(f"   Печатаемость: {data['technical_analysis']['printability']}")
            print(f"   Визуальный вес: {data['technical_analysis']['visual_weight']}")
        
        print(f"📊 Аналитика:")
        print(f"   Температура: {data['analysis']['color_temperature']['dominant']}")
        print(f"   Контрастные пары: {len(data['analysis']['harmonies']['complementary_pairs'])}")
        
        print(f"📝 Описания:")
        for key, desc in data['descriptions'].items():
            print(f"   {key}: {desc}")
    else:
        print("❌ JSON файл не найден")

if __name__ == "__main__":
    check_json_content()