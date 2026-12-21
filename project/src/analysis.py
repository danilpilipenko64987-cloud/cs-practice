import os
from pathlib import Path
import numpy as np
from load_data import load_data
import matplotlib.pyplot as plt
def calculate_sum(data, column_name):
    total = 0.0
    for row in data:
        if column_name in row and ((type(row[column_name]) == int) or (type(row[column_name]) == float)):
            total += row[column_name]
    if not total: return 0
    return round(total,2)

def calc_avg(data, column_name):
    values = []
    for row in data:
        if column_name in row and ((type(row[column_name]) == int) or (type(row[column_name]) == float)):
            values.append(row[column_name])
    if not values: return 0
    return round(sum(values)/len(values),2)

def category_sum(data, category_column, value_column):
    category = {}
    for row in data:
        categ = row.get(category_column,'unknown')
        value = row.get(value_column,0.0)
        if (type(value) == int) or (type(value) == float):
            if categ not in category:
                category[categ] = 0.0
            category[categ] += value
    return category

def compare_groups(data, group_column, value_column, group1, group2):
    sum1 = 0.0; count1 = 0
    sum2 = 0.0; count2 = 0
    for row in data:
        group = row.get(group_column, 'Unknown')
        val = row.get(value_column, 0)
        if (type(val) == int) or (type(val) == float):
            if group == group1:
                sum1 += val; count1 += 1
            elif group == group2:
                sum2 += val; count2 += 1
    avg1 = sum1 / count1 if count1 > 0 else 0.0
    avg2 = sum2 / count2 if count2 > 0 else 0.0
    return {group1: avg1, group2: avg2}


print('''
columns for input:
price_total|room_type|is_shared_room|is_private_room|max_guests|is_superhost|is_multi_listing
|is_business_listing|cleanliness_score|guest_satisfaction_score|num_bedrooms|distance_city_center
|distance_metro|attraction_index|attraction_index_norm|restaurant_index|restaurant_index_norm|longitude
|latitude|city|day_type|district|state|country_code|country_name|Crime_Index|Safety_Index
|Monthly_Average_Net_salary|Meal_at_Inexpensive_Restaurant|Taxi_price_per_Km|Monthly_Basic_Utilities
|Monthly_Rent_One_Bedroom_CC|Monthly_Rent_One_Bedroom_OCC|Monthly_Rent_Three_Bedroom_CC
|Monthly_Rent_Three_Bedroom_OCC|proximity_index
''')

head, data = load_data()

max = 0.0
categors = ''
for i in 'price_total	room_type	is_shared_room	is_private_room	max_guests	is_superhost	is_multi_listing	is_business_listing	cleanliness_score	guest_satisfaction_score	num_bedrooms	distance_city_center	distance_metro	attraction_index	attraction_index_norm	restaurant_index	restaurant_index_norm	longitude	latitude	city	day_type	district	state	country_code	country_name	Crime_Index	Safety_Index	Monthly_Average_Net_salary	Meal_at_Inexpensive_Restaurant	Taxi_price_per_Km	Monthly_Basic_Utilities	Monthly_Rent_One_Bedroom_CC	Monthly_Rent_One_Bedroom_OCC	Monthly_Rent_Three_Bedroom_CC	Monthly_Rent_Three_Bedroom_OCC	proximity_index'.split():
    t = calculate_sum(data,i)
    if t > max: max = t; categors = i

print('python part of the project:')
print('1) amount of lines:', len(data))
print('2) calc_avg: ', 'price_total:', calc_avg(data,'price_total'))
print('3) biggest category: ',categors)
print('4) category_sum: ','room_type:','total_price', category_sum(data,'room_type','price_total'))
print('5) compare_groups: shared room/Entire home: Monthly_Rent_One_Bedroom_CC\n', compare_groups(data,'room_type','Monthly_Average_Net_salary','Shared room', 'Entire home/apt'))
print('6) some number not in csv: ', (calc_avg(data,'guest_satisfaction_score'))/(calc_avg(data,'cleanliness_score')*10))

print('NumPy part of the project:')
values = np.array([row['price_total'] for row in data])
print(type(values))
print('1) .shape:', values.shape)
print('2) .mean: ', values.mean())
print('3) .max: ', values.max())
above_average = values[values > values.mean()]
print('4) mask:', above_average)
print('5) len(above_average):', len(above_average))
table = np.array([[row['price_total']  for row in data],[row['Monthly_Average_Net_salary']  for row in data]])
print('6) table.shape:', table.shape)
print('7) table[:3,:2]',table[:3,:2])

print('MatPlotLib part of the project:')
os.makedirs(Path(__file__).parent.parent / 'charts', exist_ok=True)
day_types = ['weekday', 'weekend']
avg_prices = []
for day_type in day_types:
    prices = [row['price_total'] for row in data if row.get('day_type') == day_type]
    avg_price = sum(prices) / len(prices)
    avg_prices.append(avg_price)

fig, ax = plt.subplots()
ax.plot(day_types, avg_prices, marker='o', linestyle='-')
ax.set_title('Средний ценник по разным дням')
ax.set_xlabel('Буд./Вых.')
ax.set_ylabel('Средний ценник')
fig.savefig(Path(__file__).parent.parent / 'charts' / 'line_by_day_type.png')

room_types = ['Private room', 'Entire home/apt']
avg_prices_by_room = []
for room_type in room_types:
    prices = [row['price_total'] for row in data if row.get('room_type') == room_type]
    avg_price = sum(prices) / len(prices)
    avg_prices_by_room.append(avg_price)

fig, ax = plt.subplots()
ax.bar(room_types, avg_prices_by_room,)
ax.set_title('Средний ценник по разным ЖилПлощ')
ax.set_xlabel('Разная ЖилПлощ')
ax.set_ylabel('Средний ценник')
fig.savefig(Path(__file__).parent.parent / 'charts' / 'bar_by_room_type.png')

prices = [row['price_total'] for row in data if row['price_total'] < 2000]

fig, ax = plt.subplots()
ax.hist(prices, bins=100, edgecolor='black', alpha=1)
ax.set_title('Количество покупочек на их ценник')
ax.set_xlabel('Ценник')
ax.set_ylabel('Покупочки')
fig.savefig(Path(__file__).parent.parent / 'charts' / 'histogram_prices.png')

scatter_data = [(row['price_total'], row['max_guests']) for row in data ]
x,y = [],[]
for p in scatter_data:
    x.append(p[0])
    y.append(p[1])
fig, ax = plt.subplots()
ax.scatter(x,y)
ax.set_title('Зависимость цены от максимального количества гостей')
ax.set_xlabel('Цена (руб.)')
ax.set_ylabel('Максимальное количество гостей')
fig.savefig(Path(__file__).parent.parent / 'charts' / 'scatter_price_guests.png')