"""
Проверка финальных результатов
"""
import os
import json

def check_final_results():
    """Проверяет что все обработано"""
    json_dir = "data/exported/palettes_json"
    png_dir = "data/exported/palettes_png"
    
    json_files = len([f for f in os.listdir(json_dir) if f.endswith('.json')])
    png_files = len([f for f in os.listdir(png_dir) if f.endswith('.png')])
    
    print("🎊 ФИНАЛЬНЫЕ РЕЗУЛЬТАТЫ:")
    print(f"✅ JSON палитр: {json_files} файлов")
    print(f"✅ PNG визуализаций: {png_files} файлов")
    print(f"📊 Обработано: {json_files}/4387 изображений")
    
    # Проверяем пример улучшенного JSON
    if json_files > 0:
        sample_file = os.path.join(json_dir, os.listdir(json_dir)[0])
        with open(sample_file, 'r', encoding='utf-8') as f:
            data = json.load(f)
        
        print(f"\n🔍 Пример данных (улучшенный JSON):")
        print(f"   CMYK: {data['metadata'].get('cmyk_original', 'N/A')}")
        print(f"   HEX: {data['palette']['colors_hex'][0]}")
        
        if 'technical_analysis' in data:
            print(f"   ✅ Есть технический анализ!")
            print(f"   Семейство: {data['technical_analysis']['color_family']}")
            print(f"   Печатаемость: {data['technical_analysis']['printability']}")
        else:
            print(f"   ❌ Нет технического анализа")

if __name__ == "__main__":
    check_final_results()