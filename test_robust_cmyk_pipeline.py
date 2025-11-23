"""
Надежный пайплайн с обработкой ошибок
"""
import sys
import os
sys.path.append('src')

def robust_process_image(image_path, color_db):
    """Обрабатывает одно изображение с полной обработкой ошибок"""
    try:
        from extraction.cmyk_extractor import extract_palette_from_cmyk_filename
        from analysis.color_stats import analyze_palette_colors, calculate_palette_harmonies, calculate_color_contrasts
        from validation.quality import validate_palette_quality
        from generation.palette_render import export_palette_visualization
        
        print(f"🎨 Обрабатываем: {os.path.basename(image_path)}")
        
        # Извлекаем палитру
        palette = extract_palette_from_cmyk_filename(image_path)
        if not palette:
            return None
        
        # Аналитика
        analysis = analyze_palette_colors(palette['colors_rgb'])
        analysis['harmonies'] = calculate_palette_harmonies(palette['colors_rgb'])
        analysis['contrast_matrix'] = calculate_color_contrasts(palette['colors_rgb'])
        
        # Валидация
        validation = validate_palette_quality(palette)
        
        # Визуализация
        viz_path = export_palette_visualization(palette, os.path.basename(image_path))
        
        # Пытаемся улучшенный экспорт, если не получается - обычный
        try:
            from generation.json_exporter import export_enhanced_palette_to_json
            image_info = {
                'filename': os.path.basename(image_path),
                'cmyk_original': palette['cmyk_original']
            }
            json_path = export_enhanced_palette_to_json(
                palette, analysis, validation, image_info, color_db
            )
        except Exception as e:
            print(f"⚠️  Улучшенный экспорт не удался, используем стандартный: {e}")
            from generation.json_exporter import export_palette_to_json
            image_info = {'filename': os.path.basename(image_path)}
            json_path = export_palette_to_json(palette, analysis, validation, image_info)
        
        return {
            'palette': palette,
            'analysis': analysis,
            'validation': validation,
            'viz_path': viz_path,
            'json_path': json_path
        }
        
    except Exception as e:
        print(f"❌ Критическая ошибка обработки: {e}")
        return None

def main():
    print("🛡️  Запускаем НАДЕЖНЫЙ CMYK пайплайн...")
    
    # Пытаемся загрузить базу данных
    try:
        from analysis.advanced_color_analysis import ColorDatabase
        color_db = ColorDatabase()
        print("📊 База данных цветов загружена")
    except Exception as e:
        print(f"⚠️  Не удалось загрузить базу данных: {e}")
        color_db = None
    
    # Собираем CMYK изображения
    input_dir = 'data/input/images'
    cmyk_images = []
    for root, dirs, files in os.walk(input_dir):
        for file in files:
            if file.startswith('C') and file.endswith('.png') and '_M' in file and '_Y' in file and '_K' in file:
                cmyk_images.append(os.path.join(root, file))
    
    print(f"📁 Найдено {len(cmyk_images)} CMYK изображений")
    
    results = []
    for i, image_path in enumerate(cmyk_images):
        print(f"\n[{i+1}/{len(cmyk_images)}] ", end="")
        
        result = robust_process_image(image_path, color_db)
        if result:
            results.append(result)
        
        # Прогресс каждые 100 изображений
        if (i + 1) % 100 == 0:
            print(f"📊 Прогресс: {i+1}/{len(cmyk_images)} ({((i+1)/len(cmyk_images)*100):.1f}%)")
    
    print(f"\n🎊 НАДЕЖНАЯ ОБРАБОТКА ЗАВЕРШЕНА!")
    print(f"✅ Успешно обработано: {len(results)} из {len(cmyk_images)} изображений")
    
    # Сводный отчет
    try:
        from src.generation.summary_report import generate_summary_report
        generate_summary_report()
    except Exception as e:
        print(f"⚠️  Не удалось создать сводный отчет: {e}")

if __name__ == "__main__":
    main()