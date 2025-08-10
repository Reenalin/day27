import pandas as pd

data = {
    "Name": ["Alice", "Bob", "Charlie", "David"],
    "Age": [25, 30, 35, 40],
    "City": ["NY", "LA", "NY", "Chicago"]
}
df = pd.DataFrame(data)

print(df.head(2))   
print(df.shape)     
df.info()          
print(df.describe()) 

print(df.loc[0, "Name"])  
print(df.iloc[1, 1])      
print(df[df["City"] == "NY"])
print(df[df["Age"].isin([25, 40])])


df2 = df.copy()
df2["Salary"] = [50000, None, 60000, None]
df2.fillna(0, inplace=True)     
df2.rename(columns={"City": "Location"}, inplace=True)


grouped = df.groupby("City")["Age"].mean()
print(grouped)


print(df.sort_values(by="Age", ascending=False))


df_salary = pd.DataFrame({"Name": ["Alice", "Bob"], "Salary": [50000, 55000]})
merged_df = pd.merge(df, df_salary, on="Name", how="left")


merged_df.to_csv("output.csv", index=False)
