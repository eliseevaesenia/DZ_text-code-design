#Задача 1
from tkinter import *
window = Tk()
window.title('Счётчик кликов')
window.geometry('400x400')

count = 0 #Создаём переменную для счётчика

def click():
    global count #Вроде как можно не через global, а через список, но у меня не вышло...
    count = count + 1
    label.config(text = 'Число нажатий: ' + str(count))

label = Label(text = 'Число нажатий: 0')
label.place(x = 20, y = 20, width = 100, height = 25)

button = Button(text = 'Нажмите', command = click)
button.place(x = 250, y = 20, width = 100, height = 25)

window.mainloop()

#Задача 2
from tkinter import *
window = Tk()
window.title('Конвентер температур')
window.geometry('400x400')

def convert():
    celsius = float(entry.get())
    f = celsius * 9 / 5 + 32
    label2.config(text = 'Температура в градусах Фаренгейта: ' + str(f))

label1 = Label(text = 'Введите значение температуры в градусах Цельсия: ')
label1.place(x = 20, y = 20, width = 360, height = 40)

entry = Entry(window)
entry.place(x = 20, y = 70, width = 150, height = 25)

label2 = Label(text = 'Температура в градусах Фаренгейта: 0')
label2.place(x = 20, y = 160, width = 360, height = 60)

button = Button(text = 'Конвертировать', command = convert)
button.place(x = 20, y = 110, width = 150, height = 30)

window.mainloop()
