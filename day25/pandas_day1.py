# import pandas as pd
# marks = pd.Series([80,70,90,60])
# print(marks)

# import pandas as pd
# marks = pd.Series(
#     [80,70,90,60],
#     index = ["Ali","Syed","John","Zayn"]

# )
# print(marks)


#2.DataFrame
# import pandas as pd
# data = {
#     "Name":["Zain","Ali","Sara"],
#     "Marks":[90,77,80],
#     "Age":[21,22,20]
# }
# df=pd.DataFrame(data)
# print(df)
# print(df.head())
# print(df.tail())
# print(df.info())
# print(df.describe())

# import pandas as pd
# data = {
#     "Product":["Laptop","Phone","Tablet","Watch"],
#     "Sales":[50000, 30000, 20000, 10000],
#     "Quantity":[5, 10, 8, 15]
# }

# df = pd.DataFrame(data)
# print(df)
# print(df.head())
# print(df.describe())

#3. Read CSV
# import pandas as pd
# df = pd.read_csv("day25/sales.csv")
# print(df)
# print(df.head())
# print(df.info())
#Pandas filtering
# print(df[(df["Sales"]>20000) & (df["Quantity"]>5)])
# print(df[(df["Sales"]>20000)&(df["Quantity"]>5)])
# print(df.sort_values("Sales",ascending=False))
# print(df.sort_values("Sales"))
# # print(df.sort_values("Quantity",ascending=False))

import pandas as pd
data = {
    "Product":["Laptop","Phone","Laptop","Phone"],
    "Sales":[50000,30000,40000,60000]
}
df=pd.DataFrame(data)
print(df.groupby("Product")["Sales"].sum())
print(df.isnull())
print(df.isnull().sum())