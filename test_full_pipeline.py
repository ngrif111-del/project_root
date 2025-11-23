"""
Полный пайплайн: экстракция + аналитика + валидация + экспорт
"""
import sys
import os
sys.path.append('src')

def process_single_image(image_path):
    """Обрабатывает одно изображение полным пайплайном"""
    try:
        from extraction.extractor import extract_palette
        from analysis.color_stats import analyze_palette_colors, calculate_palette_harmonies, calculate_color_contrasts
        from validation.quality import validate_palette_quality
        from generation.palette_render import export_palette_visualization
        from generation.json_exporter import export_palette_to_json
        
        print(f"\n🎨 Обрабатываем: {os.path.basename(image_path)}")
        
        # 1. Извлечение палитры
        palette = extract_palette(image_path, n_colors=5)
        if not palette:
            return None
        
        # 2. Аналитика
        analysis = analyze_palette_colors(palette['colors_rgb'])
        analysis['harmonies'] = calculate_palette_harmonies(palette['colors_rgb'])
        analysis['contrast_matrix'] = calculate_color_contrasts(palette['colors_rgb'])
        
        # 3. Валидация
        validation = validate_palette_quality(palette)
        
        # 4. Визуализация
        viz_path = export_palette_visualization(palette, os.path.basename(image_path))
        
        # 5. JSON экспорт
        image_info = {
            'filename': os.path.basename(image_path),
            'size': palette.get('image_size', 'unknown')
        }
        json_path = export_palette_to_json(palette, analysis, validation, image_info)
        
        # 6. Вывод результатов
        print(f"✅ Аналитика:")
        print(f"   - Температура: {analysis['dominant_temperature']}")
        print(f"   - Яркость: {analysis['brightness_mean']:.1f} ± {analysis['brightness_std']:.1f}")
        print(f"   - Контрастные пары: {len(analysis['harmonies']['complementary_pairs'])}")
        
        print(f"✅ Валидация: {'PASS' if validation['is_valid'] else 'FAIL'}")
        if validation['warnings']:
            for warning in validation['warnings']:
                print(f"   ⚠️  {warning}")
        
        return {
            'palette': palette,
            'analysis': analysis,
            'validation': validation,
            'viz_path': viz_path,
            'json_path': json_path
        }
        
    except Exception as e:
        print(f"❌ Ошибка обработки {image_path}: {e}")
        import traceback
        traceback.print_exc()
        return None

def main():
    """Обрабатываем все изображения в папке"""
    print("🚀 Запуск полного пайплайна...")
    
    input_dir = 'data/input/images'
    
    # Собираем все изображения из всех подпапок
    image_files = []
    for root, dirs, files in os.walk(input_dir):
        for file in files:
            if file.lower().endswith(('.png', '.jpg', '.jpeg')):
                image_files.append(os.path.join(root, file))
    
    print(f"📁 Найдено {len(image_files)} изображений для обработки")
    
    results = []
    for image_path in image_files:
        result = process_single_image(image_path)
        if result:
            results.append(result)
    
    print(f"\n🎊 ОБРАБОТКА ЗАВЕРШЕНА!")
    print(f"✅ Успешно обработано: {len(results)} изображений")
    print(f"💾 PNG палитры: data/exported/palettes_png/")
    print(f"💾 JSON данные: data/exported/palettes_json/")
    
    # Статистика
    valid_count = sum(1 for r in results if r['validation']['is_valid'])
    print(f"📊 Валидных палитр: {valid_count}/{len(results)}")

if __name__ == "__main__":
    main()