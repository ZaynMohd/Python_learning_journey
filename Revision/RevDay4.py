#*************** 1. File Handling *****************
# file = open("notes1.txt", "w")
# file.write("Hello, Iam Zain!\n")
# file.write("Learnig python file handling.\n")
# file.write("My goal is to become AI Engg.")
# file.close()
# print("File created successfully!")

#Reading file data
# file = open("notes1.txt", "r")
# content = file.read()
# print(content)
# file.close()

#To append new content
# file = open("notes1.txt","a")
# file.write("\nDay 4 File Handling")
# file.close()
# print("Content added successfully")

#======== readline() - one line at a time ===========
# file = open("notes1.txt","r")
# line1 = file.readline()
# line2 = file.readline()
# print("Line 1: ",line1)
# print("Line 2: ",line2)
# file.close()

#======== readlines() - all lines at once ==========
# file = open("notes1.txt","r")
# lines = file.readlines()
# print(lines)
# for line in lines:
#     print(line)
# file.close()

#with open() - no need to write file.close(), it automatically closes the file
# with open("notes1.txt","r") as file:
#     content  = file.read()
#     print(content)


#*************** 2. Exception Handling *****************
# try:
#     num1 = 10
#     num2 = 8
#     num3 = 2
#     num4 = 0
#     result1 = num1 / num2
#     print(result1)
#     result2 = num2 / num3 
#     print(result2)
#     result3 = num3 / num4
#     print(result3)
# except ZeroDivisionError:
#     print("Cannot divide with zero")

#else - it will only execute when there is no exception
# try:
#     num1 = 10
#     num2 = 2
#     result = num1 / num2
# except ZeroDivisionError:
#     print("Cannot divide with zero")
# else:
#     print("Result: ", result)
#     print("Division successful")

#finally - it normally executes everytime
# try:
#     a = 20
#     b = 5
#     result1 = a / b
# except ZeroDivisionError:
#     print("Cannot divide with zero")
# else:
#     print("Result: ", result1)
# finally:
#     print("Task completed!!")

#raise - it is used to generate the exception
marks = 101
if marks < 0 or marks > 100:
    raise ValueError("Marks must be between 0 and 100")
print("Valid marks")