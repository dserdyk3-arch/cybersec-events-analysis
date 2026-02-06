pandas>=1.5.0
matplotlib>=3.6.0
seaborn>=0.12.0
# Анализ событий информационной безопасности

## Описание проекта
Анализ распределения событий информационной безопасности по типам на основе данных из JSON файла.

## Установка зависимостей
```bash
conda create -n cybersecurity_analysis python=3.9 pandas matplotlib seaborn
conda activate cybersecurity_analysis
```

Или через pip:
```bash
pip install -r requirements.txt
```

## Запуск анализа
```bash
python analysis.py
```

## Результаты
После запуска создаются:
1. `events_distribution.png` - график распределения событий
2. `event_statistics.csv` - таблица со статистикой

## Структура проекта
```
cybersecurity_project/
├── analysis.py          # Основной скрипт анализа
├── events.json          # Исходные данные
├── requirements.txt     # Зависимости
├── README.md           # Документация
├── events_distribution.png  # График результатов
└── event_statistics.csv     # Статистика
```

## Автор
Сердюк Д.О.