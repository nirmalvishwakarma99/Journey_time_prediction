import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns
from src.data_loader import df
import datetime as dt

# step2
df.isnull().sum()
df.info()


df['Arrival_min']=pd.to_timedelta(df['Arrival_time']).dt.total_seconds()/60
df['Departure_min']=pd.to_timedelta(df['Departure_Time']).dt.total_seconds()/60

df[['Arrival_min','Departure_min']] 
df[['SN','Arrival_min','Departure_min']][8:30]

df['num_stops']=df.groupby('Train_No')['Train_No'].transform('count')



df=df.sort_values(by=['Train_No','SN'])
Origine_station_index=df.groupby('Train_No')['SN'].idxmin()
End_station_index=df.groupby('Train_No')['SN'].idxmax()

origin_df = df.loc[Origine_station_index, ['Train_No', 'Departure_min']]
destination_df = df.loc[End_station_index, ['Train_No', 'Arrival_min']]
journey_df = origin_df.merge(destination_df, on='Train_No')

journey_df['Journey_time']=journey_df['Arrival_min']-journey_df['Departure_min']

journey_df.loc[journey_df['Journey_time'] < 0, 'Journey_time'] += 1440


stops_df = df.groupby('Train_No').size().reset_index(name='Num_Stops')

distance_df = df.groupby('Train_No')['Distance'].max().reset_index()
distance_df.rename(columns={'Distance': 'Total_Distance'}, inplace=True)



merged_df = journey_df.merge(stops_df, on='Train_No')
final_df = merged_df.merge(distance_df, on='Train_No')
final_df = final_df[['Train_No', 'Total_Distance', 'Num_Stops', 'Journey_time']]


# print("Duplicate Train_No:", final_df['Train_No'].duplicated().sum())
# print("\nMissing values:\n", final_df.isnull().sum())
# print("\nNegative Distance:", (final_df['Total_Distance'] < 0).sum())
# print("Stops < 2:", (final_df['Num_Stops'] < 2).sum())
# print("Time <= 0:", (final_df['Journey_time'] <= 0).sum())
# print("\nSummary:\n", final_df.describe())
# print("\nCorrelation:\n", final_df[['Total_Distance', 'Num_Stops', 'Journey_time']].corr())
# print("\nTop Journey Times:\n", final_df.sort_values('Journey_time', ascending=False).head())
# print("\nSmall Journey Times:\n", final_df.sort_values('Journey_time').head())

# sns.scatterplot(x=final_df['Total_Distance'], y=final_df['Journey_time'])
# print(plt.show())

journey_df[journey_df['Journey_time']==0]

pd.set_option('display.max_columns', None)  # show all columns
pd.set_option('display.max_rows', None)     # show all rows (careful for very large data)
pd.set_option('display.width', None)        # auto-adjust width
pd.set_option('display.max_colwidth', None) # show full column content
# print(df[0:5])


# df_filtered=df[df['Train_No'].isin([12617,12851,16318,18233,18477,22633])]
# first_last_rows = pd.concat([
#     df_filtered.groupby('Train_No', group_keys=False).head(1),  # first row
#     df_filtered.groupby('Train_No', group_keys=False).tail(1)   # last row
# ])
# # print(first_last_rows)
# print(len(df_filtered))


# # List of train numbers to remove
trains_to_remove = [12617, 12851, 16318, 18233, 18477, 22633]
final_df = final_df[~final_df['Train_No'].isin(trains_to_remove)]
final_df.reset_index(drop=True, inplace=True)

# # print(final_df.head())
final_df.shape
print(final_df[0:101])

# print(journey_df.info())
# print(journey_df.head())
# print(df[df.columns[15::]])

