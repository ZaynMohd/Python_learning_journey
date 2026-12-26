#1. Class and Object - Class (Blueprint) ; Object (Actual Instance)
# class student:                                      #Class
#     def study(self):
#         print("Student is studying")

# s1 = student()                                      #Object
# s1.study()                                          #Method


# class Student:
#     def __init__(self, name, age):
#         self.name = name
#         self.age = age
#     def display(self):
#         print(self.name)
#         print(self.age)
# s1 = Student("Zain",20)
# s2 = Student("Ali",21)
# s1.display()
# s2.display()

# class Student:
#     def __init__(self, name, age, course):
#         self.name = name
#         self.age = age
#         self.course = course
#     def display(self):
#         print(self.name, self.age, self.course)

# s1 = Student("Zain",21,"CSD")
# s2 = Student("Ali",20,"AI")
# s3 = Student("Hannan",21,"ECE")
# s1.display()
# s2.display()
# s3.display()



#2. OOPS
#================Inheritance==================
# class Aninal:
#     def eat(self):
#         print("Animal is eating")

# class Dog(Aninal):
#     def bark(self):
#         print("Dog is barking")

# d1 = Dog()
# d1.eat()            #Here inheriting the eat() method from Animal class
# d1.bark()

#Task for Inheritance
# class Employee:
#     def work(self):
#         print("Employee is working")
# class Developer(Employee):
#     def code(self):
#         print("Developer is writing code")
# employ = Developer()
# employ.work()
# employ.code()

#===================Encapsulation======================
# class Bank:
#     def __init__(self):
#         self.__balance = 5000
#     def show_balance(self):
#         print(self.__balance)
#     def deposit(self, amount):
#         self.__balance += amount
#         print("Amount deposited")
# b = Bank()
# b.show_balance()
# b.deposit(2000)
# b.show_balance()

#Task for Encapsulation
# class BankAccount:
#     def __init__(self):
#         self.__balance = 10000
#     def initial_balance(self):
#         print("Initial Balance: ",self.__balance)
#     def deposit(self, amount):
#         self.__balance += amount
#         print("Deposited: ", amount)
#     def withdraw(self, amount):
#         self.__balance -= amount
#         print("Withdrawn: ", amount)
#     def check_balance(self):
#         print("Current Balance: ", self.__balance)

# a = BankAccount()
# a.initial_balance()
# a.deposit(2000)
# a.withdraw(3000)
# a.check_balance()

#======================Polymorphism - Poly: Many; Morphism: Forms================
#Method Overriding
# class Animal:
#     def sound(self):
#         print("Animals makes a sound")
# class Dog(Animal):
#     def sound(self):
#         print("Bark")
# class Cat(Animal):
#     def sound(self):
#         print("Meow")

# a = Animal()
# dog = Dog()
# cat = Cat()
# a.sound()
# dog.sound()
# cat.sound()

#With Different Cases
# class Car:
#     def start(self):
#         print("Car starts with a key")
# class Bike:
#     def start(self):
#         print("Bike starts with a button")
# class Bus:
#     def start(self):
#         print("Bus starts with a key")

# vehicles = [Car(), Bike(), Bus()]
# for v in vehicles:
#     v.start()

#Task for Polymorphism
# class UPI:
#     def pay(self, amount):
#         print("Paid", amount, "UPI")
# class CreditCard:
#     def pay(self, amount):
#         print("Paid", amount, "using Credit Card")
# class Cash:
#     def pay(self, amount):
#         print("Paid", amount, "using Cash")

# a = UPI()
# b = CreditCard()
# c = Cash()
# a.pay(500)
# b.pay(1000)
# c.pay(200)

#=======================Abstraction==========================
#Python uses ABC - Abstract base class & abstractmethod() - defines a method that child must implement
# from abc import ABC, abstractmethod
# class Animal(ABC):

#     @abstractmethod
#     def sound(self):
#         pass

# class Dog(Animal):
#     def sound(self):
#         print("Dog barks")

# class Cat(Animal):
#     def sound(self):
#         print("Cat meows")

# d = Dog()
# c = Cat()
# d.sound()
# c.sound()

#Task for Abstraction
from abc import ABC, abstractmethod
class Shape(ABC):

    @abstractmethod
    def area(self):
        pass
class Circle(Shape):
    def __init__(self,radius):
        self.radius = radius
        
    def area(self):
        print("Area of Circle: ", 3.14 * self.radius * self.radius)
class Rectangle(Shape):
    def __init__(self, length, breadth):
        self.length = length
        self.breadth = breadth
    def area(self):
        print("Area of Rectangle: ", self.length * self.breadth)

c = Circle(5)
r = Rectangle(10,5)
c.area()
r.area()