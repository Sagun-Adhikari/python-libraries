import pandas as pd
# 1d(series) data structure
# data=[10,20,30,40,50]
# s=pd.Series(data)
# print(s)



# 2ddata (dataframe) data structure
# data2={
#     "name":["alice","bob","charlie"],
#     "age":[25,30,35],
# }
# op=pd.DataFrame(data2)
# print(op)

# load csv file
df=pd.read_csv("D:\py\pandas\Student.csv")
print(df.head())


# filter the rows where maths marks are greater than 80
df=pd.read_csv("D:\py\pandas\Student.csv")
updated=df[df["Maths"]>80]
print(updated)


