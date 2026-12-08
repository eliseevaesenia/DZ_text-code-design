# Задача 1
# Оказывает, исправлять чужой код - это ещё сложнее, чем писать его с нуля самостоятельно
class Book():
    def __init__(self, title, author, year, genre):
        self.title = title
        self.author = author
        self.genre = genre
        self.year = year
        self.is_available = True

    def available_book(self):
        self.is_available = True
        print(f"Book {self.title} available")

class Library():
    def __init__(self):
        self.books = [] #создаем список книг в бибилиотеки

    def add_book(self, book):
        self.books.append(book) # добавляем книгу в бибилиотеку

    def show_available_books(self):
        print("Доступные книги: ")
        for book in self.books:
            if book.is_available == True:
                print(f"-- {book.title}, {book.author}, {book.year}, {book.genre} ")

my_library = Library()

book1 = Book("1984", "Джордж Оруэл", "1949", "антиутопия")
book2 = Book("Сумерки", "Стефани Майер", "2005", "романтическая комедия в 6 актах")

my_library.add_book(book1)
my_library.add_book(book2)

book2.is_available
my_library.show_available_books()


#Задача 2
class Restaurant():

    def __init__(self, restaurant_name, cuisine_type):
        self.restaurant_name = restaurant_name
        self.cuisine_type = cuisine_type

    def describe_restaurant(self):
        print('Название ресторана:', self.restaurant_name )
        print('Тип кухни:', self.cuisine_type)

    def open_restaurant(self):
        print('Ресторан открыт!')

restaurant = Restaurant('Хачапури и вино', 'грузинская кухня')

restaurant.describe_restaurant()
restaurant.open_restaurant()


# Задача 3
class Shape():
    def __area__(self): #Метод area тоже нужно писать с нижними подчёркиваниями? Или это не обязательно? 
        pass

class Rectangle(Shape):

    def __init__(self, width, height):
        self.width = width
        self.height = height

    def __area__(self):
         return self.width * self.height

class Circle(Shape):

    def __init__(self, radius):
        self.radius = radius

    def __area__(self):
        return 3.14 * self.radius ** 2


rectangle1 = Rectangle(7, 1)
rectangle2 = Rectangle(3, 8)

circle1 = Circle(5)
circle2 = Circle(10)

print('Площадь первого прямоугольника:', rectangle1.__area__())
print('Площадь второго прямоугольника:', rectangle2.__area__())

print('Площадь первого круга:', circle1.__area__())
print('Площадь второго круга:', circle2.__area__())
