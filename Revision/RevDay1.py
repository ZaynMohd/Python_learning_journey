#1. Functions
# def greet(name):
#     print("Hello", name)

# greet("Zain")
# greet("Hannan")

# def add(a, b):
#     return a + b      #task
# result=add(10, 20)    #store
# print(result)

# a = 17
# b = 5
# print(a % b)

#H/W -1 (Even or Odd)
# a = int(input("Enter a number: "))
# if a % 2 == 0:
#     print("Number is EVEN")
# else:
#     print("Number is ODD")

#H/W -2 (Multiplication Table)
# num = int(input("Enter a number: "))
# print(num,"X 1 =",num*1)
# print(num,"X 2 =",num*2)
# print(num,"X 3 =",num*3)
# print(num,"X 4 =",num*4)
# print(num,"X 5 =",num*5)
# print(num,"X 6 =",num*6)
# print(num,"X 7 =",num*7)
# print(num,"X 8 =",num*8)
# print(num,"X 9 =",num*9)
# print(num,"X 10 =",num*10)

#Improved version
# num = int(input("Enter a number: "))
# for i in range(1, 11):
#     print(num,"X", i, "=", num * i)

#H/W -3 (Simple Calculator)
# a = int(input("Enter the 1st number: "))
# b = int(input("Enter the 2nd number: "))
# print("Addition: ", a + b)
# print("Subtraction: ", a - b)
# print("Multiplication: ", a * b)
# print("Division: ", a / b)

print("--Number Guessing Game")
num = 7
i = int(input("Guess the number: "))
if num == i:
    print("Correct Guess!🎉")
elif num < i:
    print("Too High")
else:
    print("Too Low")