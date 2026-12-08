def input_x():
    num = int(input('Введите число не меньше 1: '))
    return num

def count(num):
    for i in range(1, num + 1):
        print(i)

num = input_x()
count(num)
