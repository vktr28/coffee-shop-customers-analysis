import pandas as pd
import numpy as np
from sklearn.preprocessing import OneHotEncoder
from sklearn.preprocessing import StandardScaler
from sklearn.cluster import KMeans
import matplotlib.pyplot as plt

df = pd.read_csv("coffee_shop_customers.csv")

### Remember we need to numerize the data. Let's begin with the day type and set 0 for Weekday, 1 for Weekend
df['preferred_day_type'] = df['preferred_day_type'].map(lambda x: 0 if x == 'Weekday' else 1)

### Now let's switch to the time of the day
times = pd.get_dummies(df['preferred_time_of_day'])
df = pd.concat([df, times], axis= 1)

### Now we need to get rid of few columns. For example customer ID, product and preferred time of a day (categorical), total revenue (it consist of frequency x avg trans val)
df = df.drop(columns = ['preferred_time_of_day', 'customer_id', 'favorite_product', 'total_revenue'])

### After leaving only the necessary data, we need to scale the numerical data in order to make the process of clustering smooth
numeric_features = [
    'purchase_frequency',
    'avg_transaction_value',
    ]
binary_features = [
    'preferred_day_type',
    'Morning',
    'Afternoon',
    'Evening'
    ]
scaler = StandardScaler()
df_scaled = scaler.fit_transform(df[numeric_features])
df_scaled = pd.DataFrame(df_scaled, columns = numeric_features, index = df.index)
data = pd.concat([df_scaled, df[binary_features]], axis=1)

### After preparing the data we can finally come to the clustering process

kmeans = KMeans(n_clusters = 3, random_state = 42, n_init = 10)
df['cluster'] = kmeans.fit_predict(data)
features = numeric_features + binary_features
#analysis = df.groupby('cluster')[features].mean().round(2)
analysis = df.groupby('cluster').agg({
    'purchase_frequency': 'mean',
    'avg_transaction_value': 'mean', 
    'preferred_day_type': 'mean', # % Weekend
    'Morning': 'mean', # % who prefer Morning
    'Afternoon': 'mean',
    'Evening': 'mean'  # % who prefer Evening
}).round(2)

print(analysis.to_string())
