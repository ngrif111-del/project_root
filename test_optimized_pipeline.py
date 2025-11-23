"""
Оптимизированный пайплайн с кэшированием
"""
import sys
import os
sys.path.append('src')

def process_with_cache(image_path, db):
    """Обрабатывает изображение с использованием кэша"""
    # Проверяем кэш
    if db.is_cached(image_path):
        print(f"📁 Используем кэш для: {os.path.basename(image_path)}")
        cached = db.get_cached_result(image_path)
        return cached.get('result')
    
    # Обрабатываем если нет в кэше
    try:
        from extraction.extractor import extract_palette
        from analysis.color_stats import analyze_palette_colors, calculate_palette_harmonies, calculate_color_contrasts
        from validation.quality import validate_palette_quality
        from generation.palette_render import export_palette_visualization
        from generation.json_exporter import export_palette_to_json
        
        print(f"🎨 Обрабатываем: {os.path.basename(image_path)}")
        
        # Полный пайплайн
        palette = extract_palette(image_path, n_colors=5)
        if not palette:
            return None
        
        analysis = analyze_palette_colors(palette['colors_rgb'])
        analysis['harmonies'] = calculate_palette_harmonies(palette['colors_rgb'])
        analysis['contrast_matrix'] = calculate_color_contrasts(palette['colors_rgb'])
        
        validation = validate_palette_quality(palette)
        
        # Экспорт
        export_palette_visualization(palette, os.path.basename(image_path))
        
        image_info = {'filename': os.path.basename(image_path)}
        json_path = export_palette_to_json(palette, analysis, validation, image_info)
        
        result = {
            'palette': palette,
            'analysis': analysis, 
            'validation': validation,
            'json_path': json_path
        }
        
        # Сохраняем в кэш
        db.save_result(image_path, result)
        
        return result
        
    except Exception as e:
        print(f"❌ Ошибка: {e}")
        return None

def main():
    from utils.database import PaletteDatabase
    
    print("🚀 Оптимизированный пайплайн с кэшированием...")
    
    db = PaletteDatabase()
    input_dir = 'data/input/images'
    
    # Собираем изображения
    image_files = []
    for root, dirs, files in os.walk(input_dir):
        for file in files:
            if file.lower().endswith(('.png', '.jpg', '.jpeg')):
                image_files.append(os.path.join(root, file))
    
    print(f"📁 Найдено {len(image_files)} изображений")
    
    results = []
    for image_path in image_files:
        result = process_with_cache(image_path, db)
        if result:
            results.append(result)
    
    print(f"\n🎊 ЗАВЕРШЕНО! Обработано: {len(results)}")

if __name__ == "__main__":
    main()