import matplotlib.pyplot as plt
import pandas as pd
import numpy as np

content = pd.read_csv("coffee_shop_customers.csv")

### Let's make some comparison charts

revenue_day = content.groupby('preferred_day_type')['total_revenue'].mean().round(2)
revenue_day = list(revenue_day)

revenue_time = list(content.groupby('preferred_time_of_day')['total_revenue'].mean().round(2))
revenue_prod = list(content.groupby('favorite_product')['total_revenue'].mean().round(2))

x = ['Weekday', 'Weekend']
x1 = ['Morning', 'Afternoon', 'Evening']
x2 = ['Cappucino', 'Espresso', 'Latte', 'Pastry', 'Sandwich', 'Specialty Drink', 'Tea']

y = [revenue_day[0], revenue_day[1]]
y1 = [revenue_time[2], revenue_time[0], revenue_time[1]]
y2 = []
for price in revenue_prod:
    y2.append(price)
plt.bar(x,y, color = "#0040a6", width = 0.3)
plt.grid(axis = 'y')
plt.show()

plt.bar(x1, y1, color="#b100cc", width = 0.3)
plt.grid(axis = 'y')
plt.show()

plt.bar(x2, y2, color="#870032", width = 0.5)
plt.grid(axis = 'y')
plt.show()
