"""
Тестируем экстракцию + визуализацию палитр
"""
import sys
import os
sys.path.append('src')

def main():
    print("🎨 Тестируем полный пайплайн экстракции и визуализации...")
    
    try:
        from extraction.extractor import extract_palette
        from generation.palette_render import export_palette_visualization
        
        # Тестируем на разных изображениях
        test_images = [
            'data/input/images/color_blocks.jpg',
            'data/input/images/gradient.jpg', 
            'data/input/images/test_image.jpg'
        ]
        
        for image_path in test_images:
            if os.path.exists(image_path):
                print(f"\n🖼️  Обрабатываем {os.path.basename(image_path)}...")
                palette = extract_palette(image_path, n_colors=5)
                
                if palette:
                    print(f"🎊 Палитра извлечена!")
                    
                    # Создаем визуализацию
                    viz_path = export_palette_visualization(
                        palette, 
                        os.path.basename(image_path)
                    )
                    
                    print(f"💾 Визуализация сохранена: {viz_path}")
                    
                    # Выводим цвета
                    for i, (hex_color, weight) in enumerate(zip(palette['colors_hex'], palette['weights'])):
                        print(f"   {i+1}. {hex_color} ({weight:.1%})")
                else:
                    print(f"❌ Не удалось извлечь палитру из {image_path}")
            else:
                print(f"❌ Изображение не найдено: {image_path}")
                
    except Exception as e:
        print(f"❌ Ошибка при тестировании: {e}")
        import traceback
        traceback.print_exc()

if __name__ == "__main__":
    main()