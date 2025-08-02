import pandas as pd

data = {
    'Name': ['smita', 'kunj', 'sam', 'divya'],
    'Age': [20, 19, 45, 28],
    'City': ['Kolkata', 'kanpur', 'ranchi', 'bihar']
}

df = pd.DataFrame(data)
print("data frame")
print(df)

#select only the rows from a Pandas Data Frame where the 'Age' is greater than 30
print("------------------------------") 

print("age greater than 30")
df2 = df[df['Age'] > 30]
print(df2)

#sort the Data Frame by the 'Age' column in ascending order?
print("------------------------------")
print("age column sorted in ascending")
df3 = df.sort_values(by='Age')
print(df3)

# Fill NaN values with a default (e.g., 0 or 'Unknown')

df_filled = df.fillna("unknown")

# Drop rows with any NaN values
df_dropped = df.dropna()

df4 = df.drop(columns=['City'])
print("------------------------------")
print(df4) 

#merge two Pandas Data Frames based on a common column?
print("------------------------------")
df1 = pd.DataFrame({
    'ID': [1, 2, 3],
    'Name': ['smita', 'kunj', 'sam']
})

df2 = pd.DataFrame({
    'ID': [1, 2, 4],
    'Age': [20, 19, 45]
})

merged_df = pd.merge(df1, df2, on='ID', how='inner')  
print(merged_df)
 
#add a new column to an existing Pandas Data Frame? 
print("------------------------------")
df['branch'] = ['CSE', 'CSE', 'ECE', 'CSE']       
print(df)

# rename a column in a Pandas Data Frame?
print("------------------------------")
df_renamed = df.rename(columns={'Age': 'Years'})
print(df_renamed)

# How do you get the summary statistics (e.g. mean, median, count) of a Pandas Data Frame?
print("------------------------------")
print(df.describe())  # numeric stats like mean, std, count
print(df['Age'].median())  # median 

# How do you check if a Pandas Data Frame is empty? 
print("------------------------------")
fun1 = df.empty
print(fun1)  
 