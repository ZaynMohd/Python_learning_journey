#EASY WAY TO REMEMBER
#inner - only common
#left- left all
#right - right all
#outer - both all




#1.merge()
# import pandas as pd
# students = pd.DataFrame({
#     "ID":[1,2,3,4,5,6],
#     "Name":["Zain","Ali","Sara","John","Ahmed","Sadiq"]
# })
# marks = pd.DataFrame({
#     "ID":[1,2,3,4,5,6],
#     "Marks":[88,90,79,92,84,80]
# })
# result = pd.merge(students,marks,on="ID")   #on="ID" - this is the key is used to join both the tables
# print(result)


#2. how="inner"
# import pandas as pd
# students = pd.DataFrame({
#     "ID":[1,2,3,4,5,6],
#     "Name":["Zain","Ali","Sara","John","Ahmed","Sadiq"]
# })
# marks = pd.DataFrame({
#     "ID":[1,2,3,4,7,8],
#     "Marks":[88,90,79,92,84,80]
# })
# result = pd.merge(students,marks,on="ID",how="inner")
# print(result)


#3.how="left"
# import pandas as pd
# students = pd.DataFrame({
#     "ID":[1,2,3,4,5,6],
#     "Name":["Zain","Ali","Sara","John","Ahmed","Sadiq"]
# })
# marks = pd.DataFrame({
#     "ID":[1,2,3,4,7,8],
#     "Marks":[88,90,79,92,84,80]
# })
# result = pd.merge(students,marks,on="ID",how="left") #how="right" - for all records of right dataframe
# print(result)

#4.how="outer"
import pandas as pd
students = pd.DataFrame({
    "ID":[1,2,3,4,5,6],
    "Name":["Zain","Ali","Sara","John","Ahmed","Sadiq"]
})
marks = pd.DataFrame({
    "ID":[1,2,3,4,7,8],
    "Marks":[88,90,79,92,84,80]
})
result = pd.merge(students,marks,on="ID",how="outer")  #It keeps all records of both the DataFrames
print(result)  #And in place of missing values it prints NaN


#5. join()
import pandas as pd
students = pd.DataFrame ({
    "Name":["Zain","Ali","Sara","John","Ahmed","Sadiq"]
}, index=[1, 2, 3, 4, 5, 6])
marks = pd.DataFrame({
    "ID":[1,2,3,4,5,6],
    "Marks":[88,90,79,92,84,80]
}, index=[1, 2, 3, 4, 5, 6])
result = students.join(marks)
print(result)