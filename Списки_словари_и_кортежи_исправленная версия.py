#Задание 1
sport_list = ['футбол', 'баскетбол']
p = input('Введите ваш любимый вид спорта: ')
sport_list.append(p)
sport_list.sort()
print(sport_list)

#Задание 2
cite_tuple = (
    ('Санкт-Петербург', 5.6, 1439),
    ('Москва', 13.2, 2561.5),
    ('Казань', 1.3, 641.2)
)

print('Город:', cite_tuple[0][0])
print('Количество жителей:', cite_tuple[0][1], 'млн')
print('Площадь:', cite_tuple[0][2], 'км²')

print('Город:', cite_tuple[1][0])
print('Количество жителей:', cite_tuple[1][1], 'млн')
print('Площадь:', cite_tuple[1][2], 'км²')

print('Город:', cite_tuple[2][0])
print('Количество жителей:', cite_tuple[2][1], 'млн')
print('Площадь:', cite_tuple[2][2], 'км²')

#Задание 3
food_dict = {}
for i in range(1, 5):
  dish = input('Введите название любимого блюда: ')
  food_dict[i] = dish
print(food_dict)
q = int(input('Какой элемент из словаря вы хотите исключить (укажите порядковый номер элемента)?: '))
del food_dict[int(q)]
food_list = []
for i in food_dict:
    food_list.append(food_dict[i])
food_list.sort()
food_dict = {}
for i in range(len(food_list)):
    food_dict[i + 1] = food_list[i]
print(food_dict)
