num1 = input("Введите число 1: ")
num2 = input("Введите число 2: ")

if num1.isdigit() and num2.isdigit():

    num1 = int(num1)
    num2 = int(num2)

    num = num1 + num2
    print(num)

else:
    print("Некоректные данные")