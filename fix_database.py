"""
Принудительное создание базы данных из Excel
"""
import pandas as pd
import os

def create_database_force():
    """Создает базу данных из Excel файла"""
    excel_path = 'data/input/color_data/comprehensive_color_analysis.xlsx'
    csv_path = 'data/processed/color_database.csv'
    
    print("🔧 Принудительно создаем базу данных...")
    
    # Создаем папки если их нет
    os.makedirs('data/input/color_data', exist_ok=True)
    os.makedirs('data/processed', exist_ok=True)
    
    # Проверяем есть ли Excel файл
    if not os.path.exists(excel_path):
        print(f"❌ Excel файл не найден: {excel_path}")
        print("📁 Положите comprehensive_color_analysis.xlsx в эту папку:")
        print("   data/input/color_data/")
        return False
    
    try:
        # Читаем Excel
        print(f"📖 Читаем Excel файл: {excel_path}")
        df = pd.read_excel(excel_path)
        
        # Сохраняем как CSV
        df.to_csv(csv_path, index=False, encoding='utf-8')
        
        print(f"✅ База данных создана: {csv_path}")
        print(f"📊 Записей: {len(df)}")
        print(f"📋 Колонки: {list(df.columns)[:10]}...")  # Покажем первые 10 колонок
        
        return True
        
    except Exception as e:
        print(f"❌ Ошибка создания базы: {e}")
        return False

def verify_database():
    """Проверяет что база данных работает"""
    csv_path = 'data/processed/color_database.csv'
    
    if not os.path.exists(csv_path):
        print("❌ CSV база данных не существует")
        return False
    
    try:
        df = pd.read_csv(csv_path, encoding='utf-8')
        print(f"✅ База данных проверена: {len(df)} записей")
        
        # Проверяем можем ли найти тестовый цвет
        test_color = df[
            (df['c_original'] == 0) & 
            (df['m_original'] == 0) & 
            (df['y_original'] == 5) & 
            (df['k_original'] == 80)
        ]
        
        if not test_color.empty:
            color = test_color.iloc[0]
            print(f"🔍 Тестовый цвет C0 M0 Y5 K80 найден:")
            print(f"   RGB: ({color['rgb_r']}, {color['rgb_g']}, {color['rgb_b']})")
            print(f"   Семейство: {color['color_family']}")
            print(f"   Печатаемость: {color['is_printable']}")
        else:
            print("❌ Тестовый цвет не найден в базе")
            
        return True
        
    except Exception as e:
        print(f"❌ Ошибка проверки базы: {e}")
        return False

if __name__ == "__main__":
    if create_database_force():
        verify_database()