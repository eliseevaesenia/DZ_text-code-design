#Задание 1
import sqlite3

conn = sqlite3.connect('books.db')
cursor = conn.cursor()

#Проверка внешних ключей
cursor.execute("PRAGMA foreign_keys = ON")

#Таблица авторов
cursor.execute("""
CREATE TABLE IF NOT EXISTS Authors (
    id INTEGER PRIMARY KEY,
    first_name TEXT NOT NULL,
    last_name TEXT NOT NULL,
    birth_year INTEGER,
    death_year INTEGER,
    bio TEXT
)
""")

#Таблица книг
cursor.execute("""
CREATE TABLE IF NOT EXISTS Books (
    id INTEGER PRIMARY KEY,
    title TEXT NOT NULL,
    published_date INTEGER,
    author_id INTEGER NOT NULL,
    FOREIGN KEY (Author_id) REFERENCES Authors(id)
)
""")

conn.commit()

#Заполняем таблицы примерами
cursor.execute("SELECT COUNT(*) FROM Authors")

if cursor.fetchone()[0] == 0:
    authors = [
        (1, 'Лев', 'Толстой', 1828, 1910, 'Писатель.'),
        (2, 'Фёдор', 'Достоевский', 1821, 1881, 'Писатель и мыслитель.'),
        (3, 'Антон', 'Чехов', 1860, 1904, 'Писатель и драматург.'),
        (4, 'Александр', 'Пушкин', 1799, 1837, 'Поэт и писатель.'),
        (5, 'Михаил', 'Булгаков', 1891, 1940, 'Писатель и драматург.')
    ]

    cursor.executemany("""
    INSERT INTO Authors VALUES (?, ?, ?, ?, ?, ?)
    """, authors)

    conn.commit()


cursor.execute("SELECT COUNT(*) FROM Books")

if cursor.fetchone()[0] == 0:
    books = [
        (1, 'Война и мир', 1869, 1),
        (2, 'Анна Каренина', 1877, 1),
        (3, 'Преступление и наказание', 1866, 2),
        (4, 'Идиот', 1869, 2),
        (5, 'Братья Карамазовы', 1880, 2),
        (6, 'Вишнёвый сад', 1904, 3),
        (7, 'Чайка', 1896, 3),
        (8, 'Евгений Онегин', 1833, 4),
        (9, 'Капитанская дочка', 1836, 4),
        (10, 'Мастер и Маргарита', 1967, 5)
    ]

    cursor.executemany("""
    INSERT INTO Books VALUES (?, ?, ?, ?)
    """, books)

    conn.commit()


#Задание 2
def show_authors():
    cursor.execute('SELECT * FROM Authors')
    authors = cursor.fetchall()

    print('\nСписок авторов:')
    for author in authors:
        print(author)

def show_books():
    cursor.execute('SELECT * FROM Books')
    books = cursor.fetchall()

    print('\nСписок книг:')
    for book in books:
        print(book)


#Задание 3
def add_author():
    print('\nДобавьте нового автора')

    id = int(input('Введите id автора(только цифровое значение): '))
    first_name = input('Введите имя: ')
    last_name = input('Введите фамилию: ')
    birth_year = int(input('Введите год рождения(только цифровое значение): '))
    death_year = int(input('Введите год смерти(только цифровое значение): '))
    bio = input('Введите биографию: ')

    cursor.execute("""
    INSERT INTO Authors
    (id, first_name, last_name, birth_year, death_year, bio)
    VALUES (?, ?, ?, ?, ?, ?)
    """, (id, first_name, last_name, birth_year, death_year, bio))

    conn.commit()
    print('Автор успешно добавлен!')

def add_book():
    print("\nДобавьте новую книги")

    id = int(input('Введите id книги(только цифровое занчение): '))
    title = input('Введите название книги: ')
    published_date = int(input('Введите год публикации(только цифровое значение): '))
    author_id = int(input('Введите id автора(только цифровое значение): '))

    cursor.execute("""
    INSERT INTO Books (id, title, published_date, author_id)
    VALUES (?, ?, ?, ?)
    """, (id, title, published_date, author_id))

    conn.commit()
    print('Книга успешно добавлена!')


# Задание 4
while True:
    print('\nМеню программы:')
    print('1) Отобразить данные об авторах')
    print('2) Отобразить данные о книгах')
    print('3) Добавить нового автора')
    print('4) Добавить новую книгу')
    print('0) Выход')

    choice = input('Введите соответствующее число (1-4): ')

    if choice == "1":
        show_authors()

    elif choice == "2":
        show_books()

    elif choice == "3":
        add_author()

    elif choice == "4":
        add_book()

    elif choice == "0":
        print('Работа программы завершена')
        break

    else:
        print('Введено неверное значение')

conn.close()
