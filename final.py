import pandas as pd
import seaborn as sns
import matplotlib.pyplot as plt
import numpy as np


# importing 2 files 
users= pd.read_csv(r"D:\data analysis\final task\users_data_final_case_study.csv")

revenue =pd.read_csv(r"D:\data analysis\final task\revenue_data_final_case_study.csv")

# merging the 2 files using the user_id 
result = pd.merge(users, revenue, on='user_id')

# rename the column unnamed to transactions_id 
result.rename(columns={'Unnamed: 0': 'transactions_id'}, inplace=True)
# show all columns header in result table 
print(result.columns.tolist())

# Check for missing values count per column in users table 
print("check how many null value in users table ")
print(users.isnull().sum())
print(users.isnull().values.any())

# check for word missing in the users table
missing_word_counts_users = {}
for col in users.columns:
    missing_word_counts_users[col] = (users[col] == 'missing').sum()
print("count of missing words in users table ")
print(missing_word_counts_users)


# check if there is duplicate in the users table
print("check duplicates in users table ")
print(users.duplicated().sum())
print("unique values in users table ")
print( users['user_id'].nunique())

# Check for missing values count per column in revenue table 
print("check how many null value in revenue table")
print(revenue.isnull().sum())
print(revenue.isnull().values.any())

# check if there is duplicate in revenue table 
print("check duplicates in revenue table ")
print(revenue.duplicated().sum())
print("unique values in revenue table ")
print( revenue['user_id'].nunique())

# check for word missing in the revenue table
missing_word_counts_revenue = {}
for col in revenue.columns:
    missing_word_counts_revenue[col] = (revenue[col] == 'missing').sum()
print("count of missing words in revenue table ")
print(missing_word_counts_revenue)


# cleaning  the data after merging foe the whole data set 
# change data type to date
result['install_dt'] = pd.to_datetime(result['install_dt'])
result['created_at'] = pd.to_datetime(result['created_at'])
result['assignment_dt'] = pd.to_datetime(result['assignment_dt'])

# Check for missing values count per column in result table 
print("check how many null value in the data set")
missing_values = result.isnull().sum().sum()
print(missing_values)
print(result.isnull().values.any())

# check for word missing in the result table
missing_word_counts_result = {}
for col in result.columns:
    missing_word_counts_result[col] = (result[col] == 'missing').sum()
print("count of missing words in result table ")
print(missing_word_counts_result)


# check if there is duplicate in the result table
print("check duplicates ")
print(result.duplicated().sum())
print("unique values")
unique_values = result['user_id'].unique()
print(unique_values)
print( result['user_id'].nunique())

# exploring the data after merging
print(result.head())
print(result.info())



# Net revenue = total revenue amount - total cashout amount 
total_revenue_amount =result['revenue_amount'].sum()
total_cashout_amount =result['cashout_amount'].sum()
 

Net_revenue = total_revenue_amount - total_cashout_amount
Net_revenue =  round(Net_revenue)
print("total revenue amount =",round(total_revenue_amount))
print("total cashout amount =",round(total_cashout_amount))
print("Net revenue =",Net_revenue)

print(3400000 /5000000 )

# Revenue amount by different ad formats 
revenue_by_ad_format = result.groupby('ad_unit_format')['revenue_amount'].sum().reset_index()
print(revenue_by_ad_format)

# chart to show the Revenue amount by different ad formats  
plt.figure(figsize=(8, 6))
plt.bar(revenue_by_ad_format['ad_unit_format'], revenue_by_ad_format['revenue_amount'], color='skyblue')

plt.title('Revenue Amount by Ad Format')
plt.xlabel('Ad Format')
plt.ylabel('Total Revenue')
plt.xticks(rotation=45)
plt.show()


# Number of impressions (transactions) for each ad format 

transactions_by_ad_format = result.groupby('ad_unit_format')['transactions_id'].nunique().reset_index()
print(transactions_by_ad_format)

# chart to show Number of impressions (transactions) for each ad format 
plt.figure(figsize=(8, 6))
plt.bar(transactions_by_ad_format['ad_unit_format'], transactions_by_ad_format['transactions_id'], color='lightgreen')

plt.title('Number of impressions (transactions) for each ad format')
plt.xlabel('Ad Format')
plt.ylabel('transaction')
plt.xticks(rotation=45)
plt.show()



# Retention for day 1, day 3 and day 7 through install_dt and created_at and count of users by user_id 
result['days_after_install'] = (result['created_at'] - result['install_dt']).dt.days

# determine day 1, 3 ,7 
result['day_1_retention'] = result['days_after_install'] == 1
result['day_3_retention'] = result['days_after_install'] == 3
result['day_7_retention'] = result['days_after_install'] == 7

retention_summary = result.groupby('install_dt').agg(
    total_users=('user_id', 'nunique'),       
    day_1_retained=('day_1_retention', 'sum'),  
    day_3_retained=('day_3_retention', 'sum'),  
    day_7_retained=('day_7_retention', 'sum')   
).reset_index()

# determine the rate for day 1, 3 ,7 
retention_summary['day_1_rate'] = retention_summary['day_1_retained'] / retention_summary['total_users']
retention_summary['day_3_rate'] = retention_summary['day_3_retained'] / retention_summary['total_users']
retention_summary['day_7_rate'] = retention_summary['day_7_retained'] / retention_summary['total_users']

print(retention_summary)

# convert install_dt to day, month format
retention_summary['install_dt'] = retention_summary['install_dt'].dt.strftime('%d-%m')

# make a heatmap chart for retention_summary with day 1 ,3 ,7 rates 
heatmap_data = retention_summary.set_index('install_dt')[['day_1_rate', 'day_3_rate', 'day_7_rate']]
plt.figure(figsize=(8, 6))
sns.heatmap(heatmap_data, cmap="YlGnBu")

plt.title('User Retention Rates Heatmap')
plt.ylabel('Install Date (Day-Month)')
plt.xlabel('Retention Day')

plt.show()

# daily new user over time 
active_users_over_time = result.groupby('install_dt')['user_id'].nunique().reset_index()

# show plot chart to show daily new  user over time or it is called (Daily new user (DAU))
plt.figure(figsize=(10, 6))
plt.plot(active_users_over_time['install_dt'], active_users_over_time['user_id'], marker='o')
plt.title('daily new userS')
plt.xlabel('Install Date')
plt.ylabel('Number of Active Users')
plt.grid(True)
plt.xticks(rotation=45)
plt.tight_layout()
plt.show()



# revenue over time 
revenue_over_time = result.groupby('install_dt')['revenue_amount'].sum().reset_index()

# show plot chart to show revenue over time  or it is called (Daily revenue (DR))
plt.figure(figsize=(10, 6))
plt.plot(revenue_over_time['install_dt'], revenue_over_time['revenue_amount'], marker='o')
plt.title('revenue Over Time')
plt.xlabel('Install Date')
plt.ylabel('revenue amount')
plt.grid(True)
plt.xticks(rotation=45)
plt.tight_layout()
plt.show()


# Number of impressions (transactions) over time 
transactions_over_time = result.groupby('install_dt')['transactions_id'].nunique().reset_index()

# show plot chart to show number transactions Over Time 
plt.figure(figsize=(10, 6))
plt.plot(transactions_over_time['install_dt'], transactions_over_time['transactions_id'], marker='o')
plt.title('transactions Over Time')
plt.xlabel('Install Date')
plt.ylabel('Number of transactions')
plt.grid(True)
plt.xticks(rotation=45)
plt.tight_layout()
plt.show()



# show the revenue type distribution
# Count the number of occurrences for each revenue_type
revenue_type_counts = result['revenue_type'].value_counts()

# Plot bar chart of the distribution
plt.figure(figsize=(8, 6))
revenue_type_counts.plot(kind='bar', color='purple')

plt.title('Distribution of Revenue Types')
plt.xlabel('Revenue Type')
plt.ylabel('Count')
plt.xticks(rotation=45)
plt.tight_layout()
plt.show()



# Replace 'missing' string with NaN
result['ad_unit_format'] = result['ad_unit_format'].replace('missing', np.nan)
# Drop rows where 'ad_unit_format' is NaN (previously 'missing')
cleaned_result = result.dropna(subset=['ad_unit_format'])

# Revenue amount by different ad formats after delete the missing words
Revenue_per_format = cleaned_result.groupby('ad_unit_format')['revenue_amount'].sum().reset_index()

# show Plot the distribution Revenue amount by different ad formats after delete the missing words as a bar chart
plt.figure(figsize=(8, 6))
plt.bar(Revenue_per_format['ad_unit_format'], Revenue_per_format['revenue_amount'],  color='pink')

plt.title('Revenue per Ad Format after cleaning')
plt.xlabel('Ad Format')
plt.ylabel('revenue amount')
plt.xticks(rotation=45)
plt.tight_layout()
plt.show()


# Number of Impressions per Ad Format after delete the missing words

transaction_per_format = cleaned_result.groupby('ad_unit_format')['transactions_id'].nunique().reset_index()

# show Plot the distribution of Number of Impressions per Ad Format after delete the missing words as a bar chart
plt.figure(figsize=(8, 6))
plt.bar(transaction_per_format['ad_unit_format'], transaction_per_format['transactions_id'],  color='pink')
print(transaction_per_format)
plt.title('Number of Impressions per Ad Format after cleaning')
plt.xlabel('Ad Format')
plt.ylabel('Transaction Count')
plt.xticks(rotation=45)
plt.tight_layout()
plt.show()



