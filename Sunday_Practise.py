import pandas as pd

df=pd.read_csv('C:\My Practice\Practise.csv')


#for(each item in df):

#print(df.groupby('City').sum('Salary'))


df_new=df.set_index('EmployeeId')

print(df_new)

#df_old=df_new.reset_index()

#print(df_old)

row=df_new.loc('2','Name')

print(row)