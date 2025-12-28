import pandas as pd
import matplotlib.pyplot as plt

data_filename = 'Advertising.csv'
df = pd.read_csv(data_filename)
print(df)
df_new = df.head(7)
print(df_new.to_string())
plt.scatter(df_new["TV"], df_new["Sales"])
plt.xlabel("TV budget")
plt.ylabel("Sales")
plt.title("TV Ads vs Sales")
plt.scatter(df["TV"], df["Sales"])
