# Задание 16.6 и 16.7
import json

import plotly.express as px

# Открываем файл
filename = 'all_eq_dicts'

with open(filename, encoding='utf-8') as f:
    all_eq_dicts = json.load(f)

# Получаем заголовок из метаданных
title = all_eq_dicts['metadata']['title']

# Получаем список землетрясений
all_eq_dicts = all_eq_dicts['features']

mags, lons, lats, titles = [], [], [], []

# Извлекаем данные из JSON
for eq_dict in all_eq_dicts:
    mags.append(eq_dict['properties']['mag'])
    lons.append(eq_dict['geometry']['coordinates'][0])
    lats.append(eq_dict['geometry']['coordinates'][1])
    titles.append(eq_dict['properties']['title'])

# Создаём карту землетрясений
fig = px.scatter_geo(
    lat=lats,
    lon=lons,
    size=mags,
    title=title,
    color=mags,
    hover_name=titles
)

fig.show()

#Задание 16.8
import json

import plotly.express as px

# Открываем JSON-файл
filename = 'all_eq_data_1_day_m1.json'

with open(filename, encoding='utf-8') as f:
    all_eq_data = json.load(f)

# Получаем заголовок из метаданных
title = all_eq_data['metadata']['title']

# Получаем список землетрясений
all_eq_dicts = all_eq_data['features']

# Создаём пустые списки
mags, lons, lats, titles = [], [], [], []

for eq_dict in all_eq_dicts:
    mags.append(eq_dict['properties']['mag'])
    lons.append(eq_dict['geometry']['coordinates'][0])
    lats.append(eq_dict['geometry']['coordinates'][1])
    titles.append(eq_dict['properties']['title'])

# Создаём интерактивную карту
fig = px.scatter_geo(
    lat=lats,
    lon=lons,
    size=mags,
    color=mags,
    hover_name=titles,
    title=title,
    color_continuous_scale='plasma',
    projection='natural earth'
)

fig.show()

#Задание 16.9
import csv

import plotly.express as px

filename = 'world_fires_1_day.csv'

with open(filename, encoding='utf-8') as f:
    reader = csv.reader(f)
    header_row = next(reader)

    lats = []
    lons = []
    brights = []

    # Извлекаем широту, долготу и яркость пожаров
    for row in reader:
        try:
            lat = float(row[0])
            lon = float(row[1])
            bright = float(row[2])

        except (ValueError, IndexError):
            # Пропускаем строки с некорректными данными
            continue

        else:
            lats.append(lat)
            lons.append(lon)
            brights.append(bright)

# Создаём карту пожаров
title = 'Активность пожаров'

fig = px.scatter_geo(
    lat=lats,
    lon=lons,
    size=brights,
    color=brights,
    title=title,
    color_continuous_scale='YlOrRd',
    labels={'color': 'Яркость пожара'},
    projection='natural earth'
)

fig.show()
