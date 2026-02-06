import pandas as pd

# Прочитать сохраненную статистику
stats = pd.read_csv('event_statistics.csv')
print("Статистика событий:")
print(stats)