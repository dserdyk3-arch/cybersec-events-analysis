import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
import json
import os

def main():
    """
    Основная функция для анализа событий информационной безопасности
    """
    print("=" * 60)
    print("АНАЛИЗ СОБЫТИЙ ИНФОРМАЦИОННОЙ БЕЗОПАСНОСТИ")
    print("=" * 60)
    
    # 1. Загрузка данных из JSON
    print("\n1. ЗАГРУЗКА ДАННЫХ ИЗ ФАЙЛА events.json")
    print("-" * 40)
    
    try:
        with open('events.json', 'r', encoding='utf-8') as file:
            data = json.load(file)
        print("✓ Файл успешно загружен")
    except FileNotFoundError:
        print("✗ Ошибка: Файл events.json не найден!")
        print("  Убедитесь, что файл находится в той же папке, что и скрипт")
        return
    except json.JSONDecodeError as e:
        print(f"✗ Ошибка: Некорректный JSON формат: {e}")
        return
    
    # 2. Создание DataFrame (датафрейма)
    print("\n2. СОЗДАНИЕ DATAFRAME")
    print("-" * 40)
    
    df = pd.DataFrame(data['events'])
    print(f"✓ Датафрейм создан")
    print(f"  Количество записей: {len(df)}")
    print(f"  Столбцы: {list(df.columns)}")
    
    # 3. Преобразование типов данных
    print("\n3. ПРЕОБРАЗОВАНИЕ ДАННЫХ")
    print("-" * 40)
    
    df['timestamp'] = pd.to_datetime(df['timestamp'])
    print("✓ Временные метки преобразованы в datetime")
    
    # 4. Извлечение типа события
    df['event_type'] = df['signature'].str.split().str[0]
    print("✓ Извлечены типы событий из поля 'signature'")
    
    # 5. Анализ распределения
    print("\n4. АНАЛИЗ РАСПРЕДЕЛЕНИЯ СОБЫТИЙ")
    print("-" * 40)
    
    event_counts = df['event_type'].value_counts()
    
    print("Распределение событий по типам:")
    print("-" * 30)
    for event_type, count in event_counts.items():
        percentage = (count / len(df)) * 100
        print(f"  {event_type}: {count} событий ({percentage:.1f}%)")
    
    print(f"\nВсего типов событий: {len(event_counts)}")
    print(f"Общее количество событий: {len(df)}")
    
    # 6. Визуализация
    print("\n5. ВИЗУАЛИЗАЦИЯ РАСПРЕДЕЛЕНИЯ")
    print("-" * 40)
    
    # Настройка стиля
    plt.style.use('seaborn-v0_8-whitegrid')
    
    # Создание фигуры
    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(15, 6))
    
    # Столбчатая диаграмма
    bars = ax1.bar(event_counts.index, event_counts.values, 
                   color=['#3498db', '#2ecc71', '#e74c3c', '#f39c12'])
    
    # Настройки первой диаграммы
    ax1.set_title('Распределение событий по типам', fontsize=14, fontweight='bold')
    ax1.set_xlabel('Тип события', fontsize=12)
    ax1.set_ylabel('Количество событий', fontsize=12)
    ax1.tick_params(axis='x', rotation=45)
    
    # Добавление значений на столбцы
    for bar in bars:
        height = bar.get_height()
        ax1.text(bar.get_x() + bar.get_width()/2., height + 0.5,
                f'{int(height)}', ha='center', va='bottom', fontweight='bold')
    
    # Круговая диаграмма
    colors = ['#3498db', '#2ecc71', '#e74c3c', '#f39c12']
    wedges, texts, autotexts = ax2.pie(event_counts.values, 
                                       labels=event_counts.index,
                                       autopct='%1.1f%%',
                                       colors=colors,
                                       startangle=90,
                                       explode=(0.05, 0.05, 0.05, 0.05))
    
    # Настройки второй диаграммы
    ax2.set_title('Доля типов событий', fontsize=14, fontweight='bold')
    
    # Настройка текста
    for autotext in autotexts:
        autotext.set_color('white')
        autotext.set_fontweight('bold')
    
    # 7. Сохранение результатов
    print("\n6. СОХРАНЕНИЕ РЕЗУЛЬТАТОВ")
    print("-" * 40)
    
    # Сохранение графика
    plt.tight_layout()
    plt.savefig('events_distribution.png', dpi=300, bbox_inches='tight')
    print("✓ График сохранен как 'events_distribution.png'")
    
    # Сохранение таблицы с распределением
    event_counts_df = pd.DataFrame({
        'event_type': event_counts.index,
        'count': event_counts.values,
        'percentage': [(count / len(df)) * 100 for count in event_counts.values]
    })
    
    event_counts_df.to_csv('event_statistics.csv', index=False, encoding='utf-8')
    print("✓ Статистика сохранена как 'event_statistics.csv'")
    
    # 8. Отображение графика
    plt.show()
    
    print("\n" + "=" * 60)
    print("АНАЛИЗ УСПЕШНО ЗАВЕРШЕН!")
    print("=" * 60)
    print("\nСозданные файлы:")
    print("  1. events_distribution.png - график распределения")
    print("  2. event_statistics.csv - таблица со статистикой")
    print("\nДатафрейм содержит следующие данные:")
    print(f"  • Всего событий: {len(df)}")
    print(f"  • Период: {df['timestamp'].min()} - {df['timestamp'].max()}")
    print(f"  • Уникальных типов событий: {len(event_counts)}")

if __name__ == "__main__":
    main()