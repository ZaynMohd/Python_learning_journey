class Person:
    def __init__(self, name, age):
        self.name = name
        self.age = age

    def display_info(self):
        print("Name:", self.name)
        print("Age:", self.age)

    def show_role(self):
        print("Iam a Person")

p1 = Person("Zain", 21)
p1.display_info()
p1.show_role()

class Student(Person):
    def __init__(self, name, age, course, marks):
        super().__init__(name, age)                         # Calls parent class constructor
        self.course = course
        self.__marks = marks
    def update_marks(self, new_marks):
        if 0 <= new_marks <= 100:
            self.__marks = new_marks
            print("Marks Updated")
        else:
            print("Invalid Marks")
    def display_info(self):
        super().display_info()                              # Reused the parents method
        print("Course:", self.course)
        print("Marks:", self.__marks)

    def show_role(self):
        print("Iam a Student")

s1 = Student("Zain",21,"CSD",89)
s1.display_info()
s1.show_role()
# s1.update_marks(95)
# s1.display_info()
# s1.update_marks(150)