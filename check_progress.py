"""
Проверка прогресса обработки
"""
import os
import json

def check_processing_progress():
    """Показывает текущий прогресс обработки"""
    json_dir = "data/exported/palettes_json"
    png_dir = "data/exported/palettes_png"
    
    if not os.path.exists(json_dir):
        print("❌ Папка с результатами не найдена")
        return
    
    json_files = [f for f in os.listdir(json_dir) if f.endswith('.json')]
    png_files = [f for f in os.listdir(png_dir) if f.endswith('.png')]
    
    total_images = 4387  # Общее количество CMYK изображений
    
    print("📊 ПРОГРЕСС ОБРАБОТКИ:")
    print(f"✅ Обработано JSON: {len(json_files)} / {total_images}")
    print(f"✅ Создано PNG: {len(png_files)} / {total_images}")
    print(f"📈 Прогресс: {(len(json_files)/total_images)*100:.1f}%")
    
    # Показываем последние обработанные файлы
    if json_files:
        print(f"\n📁 Последние обработанные:")
        for file in sorted(json_files)[-5:]:
            print(f"   {file}")
    
    # Проверяем качество данных
    if json_files:
        sample_file = os.path.join(json_dir, json_files[0])
        with open(sample_file, 'r', encoding='utf-8') as f:
            data = json.load(f)
        
        print(f"\n🔍 Пример данных из {json_files[0]}:")
        print(f"   CMYK: {data['metadata'].get('cmyk_original', 'N/A')}")
        print(f"   Цветов: {len(data['palette']['colors_hex'])}")
        if 'technical_analysis' in data:
            print(f"   Семейство: {data['technical_analysis']['color_family']}")
            print(f"   Печатаемость: {data['technical_analysis']['printability']}")

if __name__ == "__main__":
    check_processing_progress()