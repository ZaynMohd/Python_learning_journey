#1.List []- Collection of multiple values which are mutable(can change), ordered, and duplicates are allowed
# fruits=["Apple","Avacado","Mango"]
# print(fruits[-2])
# fruits.insert(2, "Zain")
# print(fruits)
# fruits.reverse()
# print(fruits)



#2.tuple ()- Collection, ordered, immutable(can't change) and duplicates are allowed
# numbers=(1,2,3,4,5)
# print(numbers[-3])
# print(numbers[-0])
# print(len(numbers))



#3. Set {}- Unordered, mutable, duplicates are not allowed(it removes duplicates automatically)
# numbers={10,20,30,40,50,50,20}
# numbers.add(45)
# numbers.remove(10)
# print(numbers)
              # Set operations
# a = {1,2,3,4}
# b = {3,4,5,6}
# print(a | b)  #Union
# print(a & b)  #Intersection
# print(a - b)  #Difference



#4. Dictionary {}- It stores the data in key value pairs
# student = {
#     "name" : "Zain",
#     "age" : 21,
#     "branch" : "CSD"
# } 
# student["marks"] = 90  #To add 
# print(student)
# print(student["age"])
# print(student["branch"])
# print(student.keys())
# print(student.values())
# print(student.items())



#5. List Comprehension - It is used to create new list with short syntax
                 #Normal Approach
# numbers = []
# for i in range(1,99):
#     numbers.append(i)
# print(numbers)

                  #List Comprehension
# num = [i for i in range(1, 99)]
# print(num)

# even = [i for i in range(1,50) if i % 2 == 0]   #With Condition
# print("Even Numbers", even)



#6. Lambda Functions
# def square(x):             #Normal function
#     return x * x
# print(square(7))

# square = lambda x: x * x     #Lambda Function
# print(square(6))

# add = lambda a,b: a + b      #Multiple Arguements
# print(add(5,6))



#7. Map, Reduce & Filter 
        # Map - Performs opertion on every element ; **Syntax - var = list(map(lamda , main_var))**
# numbers = [1,2,3,4,5]
# results = list(map(lambda x: x * 4, numbers))
# print(results)

#  Filter - Select elements on condition basis
# num = [1, 2, 3, 4, 5, 6]
# result = list(filter(lambda x: x % 2 == 0, num))
# print(result)

# Reduce - It combines all the elements & give a single result
from functools import reduce
number = [1,2,3,4,5]
resultss = reduce(lambda a,b: a+b, number)
print(resultss)
