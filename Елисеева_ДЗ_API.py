# Задание 16.1

import csv
import matplotlib.pyplot as plt
from datetime import datetime

# Строим диаграмму осадков
def plot_precipitation(filename, location):
    dates = []
    precipitations = []
    with open(filename, encoding='utf-8') as f:
        reader = csv.DictReader(f)
        for row in reader:
            try:
                date = datetime.strptime(row['DATE'], '%Y-%m-%d')
                precipitation = float(row['PRCP'])
            except (ValueError, KeyError):
                # Пропускаем строки с отсутствующими или некорректными данными
                continue
            dates.append(date)
            precipitations.append(precipitation)

    fig, ax = plt.subplots()

    ax.plot(dates, precipitations, linewidth=1)

    # Добавляем заголовок и подписи осей
    ax.set_title('Осадки в ' + location, fontsize=16)
    ax.set_xlabel('Дата')
    ax.set_ylabel('Количество осадков')

    # Поворачиваем подписи дат для удобства чтения
    fig.autofmt_xdate()

    plt.tight_layout()
    plt.show()

plot_precipitation('sitka_weather_2018_simple.csv', 'Ситке')

plot_precipitation('death_valley_2018_simple.csv', 'Долине Смерти')
