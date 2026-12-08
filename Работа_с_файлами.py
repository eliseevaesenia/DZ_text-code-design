#Задача 1
file_numbers = open('Numbers.txt', 'w')
file_numbers.write('1,')
file_numbers.write('2,')
file_numbers.write('3,')
file_numbers.write('4,')
file_numbers.write('5')
file_numbers.close()

with open ('Numbers.txt', 'r') as file_numbers:
  numbers = file_numbers.read()
print(numbers)

#Задача 2
import csv

with open('Books.csv', 'w', encoding='utf-8', newline='') as file: 
    writer = csv.writer(file)

    writer.writerow(['Книга', 'Автор', 'Год выпуска'])
    writer.writerow(['Подросток', 'Достоевский', '1875'])
    writer.writerow(['Цветы для Элджернона', 'Дэниел Киз', '1959'])
    writer.writerow(['Доверие', 'Пенелопа Дуглас', '2021'])

with open('Books.csv', 'r', encoding='utf-8') as file:
    books = file.read()

print(books)

#Задача 3
import csv

with open('Books.csv', 'w', encoding='utf-8', newline='') as file: 
    writer = csv.writer(file)

    writer.writerow(['Книга', 'Автор', 'Год выпуска'])
    writer.writerow(['Подросток', 'Достоевский', '1875'])
    writer.writerow(['Цветы для Элджернона', 'Дэниел Киз', '1959'])
    writer.writerow(['Доверие', 'Пенелопа Дуглас', '2021'])

with open('Books.csv', 'a', encoding='utf-8', newline='') as file:
    writer = csv.writer(file)

    book = input('Введите название книги: ')
    author = input('Введите автора: ')
    year = input('Введите год выпуска: ')

    writer.writerow([book, author, year])

with open('Books.csv', 'r', encoding='utf-8') as file:
    books = file.read()

print(books)
