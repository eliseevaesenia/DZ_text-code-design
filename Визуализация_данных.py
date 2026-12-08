# Задание 15.1 и 15.2 (в одном)
import matplotlib.pyplot as plt

x_values = range(1, 6)
y_values = [x ** 3 for x in x_values]

plt.scatter(x_values, y_values, c=y_values, cmap='viridis') #задаём цвет каждой точки и выбираем фиолетово-зелёную палитру
plt.title('Первые пять кубов чисел')
plt.xlabel('Число')
plt.ylabel('Куб числа')
plt.colorbar() #показываем соответствие цвета значениям
plt.show()

x_values = range(1, 5001)
y_values = [x ** 3 for x in x_values]

plt.scatter(x_values, y_values, c=y_values, cmap='plasma') #тут сине-жёлтая палитра
plt.title('Первые 5000 кубов чисел')
plt.xlabel('Число')
plt.ylabel('Куб числа')
plt.colorbar() 
plt.show()

#Задание 15.3
import matplotlib.pyplot as plt
from random import choice

class RandomWalk:
    def __init__(self, num_points=5000):
        self.num_points = num_points
        self.x_values = [0]
        self.y_values = [0]

    def fill_walk(self):
        while len(self.x_values) < self.num_points:
            x_direction = choice([1, -1])
            x_distance = choice([0, 1, 2, 3, 4])
            x_step = x_direction * x_distance

            y_direction = choice([1, -1])
            y_distance = choice([0, 1, 2, 3, 4])
            y_step = y_direction * y_distance

            if x_step == 0 and y_step == 0:
                continue

            x = self.x_values[-1] + x_step
            y = self.y_values[-1] + y_step

            self.x_values.append(x)
            self.y_values.append(y)

rw = RandomWalk(5000)
rw.fill_walk()

plt.style.use('classic')

fig, ax = plt.subplots()
ax.plot(rw.x_values, rw.y_values, linewidth=1)

ax.set_title('Молекулярное движение')
ax.set_xlabel('X')
ax.set_ylabel('Y')

plt.show()
