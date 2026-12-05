# 📊 Olist E-Commerce Performance & Logistics Analysis

This project analyzes a real-world dataset from Olist, the largest department store in the Brazilian marketplace. By merging order, item, and product data, this analysis aims to uncover critical trends in revenue generation, product performance, and logistics efficiency to drive data-backed business decisions.

## 📌 Executive Summary

Analyzed 100k+ orders from Brazil's largest e-commerce platform to identify revenue drivers and logistics bottlenecks.
**Key Findings:**

- 🚀 **Revenue Drivers:** Top 5 product categories drive more than 40% of total revenue with very freight cost that almost identical, showing no correlation between revenue and freight cost.
- 📉 **Logistics Bottleneck:** There is a little percentage of problem with logistics, instead Olist is getting better making most of their logistics achieved operational maturity in last-mile delivery.
- 💡 **Recommendation:** Implement a Cross-Subsidization and Bundling Strategy. Use the healthy, stable margins from the top 5 high-volume categories to fund targeted promotions

## 🎯 Business Problem

- 💰 **Objective 1 (Revenue Analysis):** Identify the top-performing product categories by total revenue and analyze their associated freight costs to understand profit margin dynamics.
- 📅 **Objective 2 (Growth Trends):** Track month-over-month revenue growth and sales volume to identify seasonal patterns and business momentum.
- 🚚 **Objective 3 (Logistics Efficiency):** Compare actual delivery times against estimated delivery times to measure the accuracy of Olist's logistics promises.

## 🛠️ Methodology & Tech Stack

- **Data Cleaning:** Handled missing values, standardized timestamps, removing not making sense data and cleaning up duplicated value.

  view my full data cleaning notebook:
  [olist_data_cleaning](Project\olist_data_cleaning.ipynb)

```Python
import ast
import pandas as pd
import matplotlib.pyplot as plt

# importing data by calling out csv files inside my machine
df_orders = pd.read_csv('D:\Gio\Dataset\Brazilian E-Commerce Public Dataset by Olist\olist_orders_dataset.csv')
df_order_items = pd.read_csv('D:\Gio\Dataset\Brazilian E-Commerce Public Dataset by Olist\olist_order_items_dataset.csv')
df_order_products = pd.read_csv('D:\Gio\Dataset\Brazilian E-Commerce Public Dataset by Olist\olist_products_dataset.csv')

df_merge = pd.merge(df_orders, df_order_items, on='order_id', how='inner')
df_cleaned_merge = pd.merge(df_merge, df_order_products, on='product_id', how='inner').drop(columns=['seller_id', 'customer_id', 'product_name_lenght', 'product_description_lenght', 'product_photos_qty'])

# create new column from multiplication of several column and drop unnecessary column
df_cleaned_merge_1 = df_cleaned_merge
df_cleaned_merge_1['product_dimension_cm'] = df_cleaned_merge_1[['product_length_cm', 'product_height_cm', 'product_width_cm']].prod(axis=1) # prod as a method to multiply over several column
df_cleaned_merge_1 = df_cleaned_merge_1.drop(columns=['product_length_cm', 'product_height_cm', 'product_width_cm', 'product_id'])

df_olist = df_cleaned_merge_1

cols_to_convert = ['order_purchase_timestamp', 'order_approved_at', 'order_delivered_carrier_date', 'order_delivered_customer_date', 'order_estimated_delivery_date', 'shipping_limit_date']

# change several columns from str to datetime
df_olist[cols_to_convert] = df_olist[cols_to_convert].apply(pd.to_datetime)
```

- **Exploratory Data Analysis:** Product price comparison between highest average price products and best selling products

  view my full EDA notebook:
  [olist_EDA](Project\olist_EDA.ipynb)

```Python
top_performing_product = df.groupby('product_category_name').agg(
    top_product = ('product_category_name', 'count'),
    median_price = ('price', 'median'),
    mean_price = ('price', 'mean'))

best_selling_product = top_performing_product.sort_values(by= 'top_product', ascending=False).head(10)

highest_avg_product = top_performing_product.sort_values(by='mean_price', ascending=False).head(10)

# Plotting #
fig, ax = plt.subplots(2, 1)

sns.set_theme(style='ticks')

sns.barplot(data=highest_avg_product, x='mean_price', y= highest_avg_product.index, ax=ax[0], hue= 'mean_price', palette='dark:b_r')
ax[0].legend().remove() # remove the legend for the first plot

ax[0].set_title('Top 10 Products with Highest Average Price')
ax[0].set_xlabel('')
ax[0].set_ylabel('')
ax[0].xaxis.set_major_formatter(plt.FuncFormatter(lambda x, _: f'${int(x)}')) # format x-axis labels as currency

sns.barplot(data=best_selling_product, x='top_product', y=best_selling_product.index, ax=ax[1], hue='top_product', palette='dark:b_r')
ax[1].legend().remove()

ax[1].set_title('Top 10 Best Selling Products')
ax[1].set_xlabel('')
ax[1].set_ylabel('')
ax[1].xaxis.set_major_formatter(plt.FuncFormatter(lambda x, _: f'{int(x/1000)}K'))

fig.tight_layout()
```

![Products Comparison](./product_price_comparison.png)

- **Metrics:** Calculated product revenue, product performance, correlation between price and performance, MoM, and trend of average delivery time MoM.
  View my full Analysis and Graph notebook:
  [olist_analysis_chart](Project\olist_analysis_chart.ipynb)

```Python
# Month on Month Revenue
df['months_of_orders'] = df['order_purchase_timestamp'].dt.to_period('M')

monthly_rev = df.groupby('months_of_orders').agg(
    tot_rev = ('price', 'sum'),
    tot_sold = ('product_category_name', 'count')).sort_values('months_of_orders').reset_index()

monthly_rev['tot_pct_change'] = monthly_rev['tot_rev'].pct_change()*100

monthly_rev["months_of_orders"] = monthly_rev["months_of_orders"].astype(str)
```

<div>
<style scoped>
    .dataframe tbody tr th:only-of-type {
        vertical-align: middle;
    }

    .dataframe tbody tr th {
        vertical-align: top;
    }

    .dataframe thead th {
        text-align: right;
    }

</style>
<table border="1" class="dataframe">
  <thead>
    <tr style="text-align: right;">
      <th></th>
      <th>months_of_orders</th>
      <th>tot_rev</th>
      <th>tot_sold</th>
      <th>tot_pct_change</th>
    </tr>
  </thead>
  <tbody>
    <tr>
      <th>0</th>
      <td>2016-09</td>
      <td>134.97</td>
      <td>3</td>
      <td>NaN</td>
    </tr>
    <tr>
      <th>1</th>
      <td>2016-10</td>
      <td>39672.28</td>
      <td>306</td>
      <td>29293.405942</td>
    </tr>
    <tr>
      <th>2</th>
      <td>2016-12</td>
      <td>10.90</td>
      <td>1</td>
      <td>-99.972525</td>
    </tr>
    <tr>
      <th>3</th>
      <td>2017-01</td>
      <td>107986.18</td>
      <td>896</td>
      <td>990598.899083</td>
    </tr>
    <tr>
      <th>4</th>
      <td>2017-02</td>
      <td>223661.25</td>
      <td>1785</td>
      <td>107.120254</td>
    </tr>
    <tr>
      <th>5</th>
      <td>2017-03</td>
      <td>352652.68</td>
      <td>2835</td>
      <td>57.672677</td>
    </tr>
    <tr>
      <th>6</th>
      <td>2017-04</td>
      <td>330390.97</td>
      <td>2467</td>
      <td>-6.312644</td>
    </tr>
    <tr>
      <th>7</th>
      <td>2017-05</td>
      <td>477038.11</td>
      <td>3895</td>
      <td>44.385941</td>
    </tr>
    <tr>
      <th>8</th>
      <td>2017-06</td>
      <td>416408.57</td>
      <td>3424</td>
      <td>-12.709580</td>
    </tr>
    <tr>
      <th>9</th>
      <td>2017-07</td>
      <td>475749.44</td>
      <td>4310</td>
      <td>14.250636</td>
    </tr>
    <tr>
      <th>10</th>
      <td>2017-08</td>
      <td>548959.96</td>
      <td>4713</td>
      <td>15.388462</td>
    </tr>
    <tr>
      <th>11</th>
      <td>2017-09</td>
      <td>598811.59</td>
      <td>4647</td>
      <td>9.081105</td>
    </tr>
    <tr>
      <th>12</th>
      <td>2017-10</td>
      <td>631926.38</td>
      <td>5146</td>
      <td>5.530085</td>
    </tr>
    <tr>
      <th>13</th>
      <td>2017-11</td>
      <td>973606.52</td>
      <td>8355</td>
      <td>54.069612</td>
    </tr>
    <tr>
      <th>14</th>
      <td>2017-12</td>
      <td>710060.84</td>
      <td>6044</td>
      <td>-27.069013</td>
    </tr>
    <tr>
      <th>15</th>
      <td>2018-01</td>
      <td>901444.95</td>
      <td>7814</td>
      <td>26.953199</td>
    </tr>
    <tr>
      <th>16</th>
      <td>2018-02</td>
      <td>811515.90</td>
      <td>7386</td>
      <td>-9.976100</td>
    </tr>
    <tr>
      <th>17</th>
      <td>2018-03</td>
      <td>936686.03</td>
      <td>7882</td>
      <td>15.424236</td>
    </tr>
    <tr>
      <th>18</th>
      <td>2018-04</td>
      <td>915216.92</td>
      <td>7307</td>
      <td>-2.292028</td>
    </tr>
    <tr>
      <th>19</th>
      <td>2018-05</td>
      <td>963450.72</td>
      <td>7684</td>
      <td>5.270204</td>
    </tr>
    <tr>
      <th>20</th>
      <td>2018-06</td>
      <td>837283.21</td>
      <td>6846</td>
      <td>-13.095378</td>
    </tr>
    <tr>
      <th>21</th>
      <td>2018-07</td>
      <td>793132.29</td>
      <td>6275</td>
      <td>-5.273117</td>
    </tr>
    <tr>
      <th>22</th>
      <td>2018-08</td>
      <td>826341.79</td>
      <td>7011</td>
      <td>4.187133</td>
    </tr>
  </tbody>
</table>
</div>

- **Tech Stack:** Python (Pandas, NumPy), Seaborn, Matplotlib, Jupyter.

## 📈 Key Visualizations

💰 **Objective 1 (Revenue Analysis):** together with its associated average freight cost

```Python
fig, ax = plt.subplots(2, 1, figsize= (16,10)) #2 rows, 1 column

sns.set_theme(style='ticks') # set the theme for the plots

sns.barplot(data= rev_product_plot, x='tot_rev', y='product_category_name', ax=ax[0], hue= 'tot_rev', palette='dark:b_r')
ax[0].legend().remove()
ax[0].set_title('Top 5 Revenue Product') # set the title for the first plot
ax[0].set_xlabel('')
ax[0].set_ylabel('')
ax[0].xaxis.set_major_formatter(plt.FuncFormatter(lambda x, _: f'${int (x/1000)}K')) # format x-axis labels as currency
ax[0].set_xlim(0, 1350000) # formatter don't care K need to write as the real value in column

for i in range(len(rev_product_plot)):          # len() so it adapts if you change .head(5)
    x_tip = rev_product_plot['tot_rev'].iloc[i] * 1.02      # coordinate to place the rev_pct past the bar's end
    label = f"{rev_product_plot['rev_pct'].iloc[i]:.1f}%"   # the actual % value, formatted
    ax[0].text(x_tip, i, label, va='center', fontsize=9)    # forces python to write on 1st axis


sns.barplot(data=rev_product_plot, x= 'product_category_name', y='avg_freight', ax=ax[1], hue='avg_freight', palette='dark:b') #hue means which data to set gradient, dark:b_r means light blue
ax[1].legend().remove() # remove the legend for the second plot

ax[1].set_title('Top Product, Average Freight') # set the title for the first plot
ax[1].set_xlabel('')
ax[1].set_ylabel('')
ax[1].set_yticks([])
ax[1].set_ylim(0, 20)
ax[1].tick_params(axis='x', labelrotation=45)
ax[1].yaxis.set_major_formatter(plt.FuncFormatter(lambda y, _: f'${int(y)}'))

for i in range(len(rev_product_plot)):
    x_pos = i
    y_tip = rev_product_plot['avg_freight'].iloc[i] * 1.02
    label = f"${rev_product_plot['avg_freight'].iloc[i]:.2f}"   # the actual % value, formatted
    ax[1].text(x_pos, y_tip, label, ha='center', va='bottom', fontsize=9)    # forces python to write on 2nd axis

plt.suptitle('Top Revenue Product Vs Average Freight Value', fontsize= 16)
plt.tight_layout()
```

![Objective 1: Revenue vs Average Freight Cost](./2_product_revenue_average_freight_value.png)

### **Insight:**

**Revenue is driven by customer demand and not by freight cost advantages**. The top 5 product categories generate more than 40% of company revenue with freight cost remain virtualy identical. There is a zero correlation between category accumulated revenue and average freight cost. It means that the revenue dominance is not subsidized by cheaper shipping but by strong consumer preference, high purchase frequency, and product-market fit. Since shipping costs are uniform across these top sellers, marketing budgets and inventory procurement should focus purely on maximizing volume and profit margins for these specific categories. There is no need for company to optimize freight for these items; instead, we should focus on supplier negotiation and bulk-purchasing discounts to improve unit economics. As the top categories can improve in profit, company can try to subsidize other selected lower revenue volume categories to trigger consumer impulse buying to trigger more buying volume.

📅 **Objective 2 (Growth Trends):** Month on Month revenue trends

```Python
sns.set_theme(style = 'ticks') # Applies a clean, academic style with small ticks on the axes
fig, ax = plt.subplots(figsize=(16, 8)) # Creates the canvas (fig) and the specific drawing area (ax)

sns.lineplot(data=monthly_rev, x= 'months_of_orders', y= 'tot_rev', ax=ax) # need to determine ax for despine to work
sns.despine(ax=ax) # Removes the top and right borders (called "spines") of the chart.

plt.title('Olist Revenue Trend Month to Month', fontsize=16, pad=20) # pad=20, adds 20 points of space between the title and the chart so they don't overlap.
plt.ylabel('Revenue')
plt.xlabel('Period')
plt.xticks(ticks= range(0, len(monthly_rev), 3), # making the x column appear with step 3
           rotation= 45, ha='right') # make the x rotate right on 45 degree # avoid clutter

ax.yaxis.set_major_formatter(plt.FuncFormatter(lambda y, _: f'${int(y/1000)}K')) # format y-axis labels as currency

for i in range(len(monthly_rev)):          # len() so it adapts if you change .head(5)
    x_pos = i                                                # X is now the category position (0, 1, 2, 3, 4)
    y_tip = monthly_rev['tot_rev'].iloc[i] * 1.02   # coordinate to place the rev_pct past the bar's end
    label = f"{monthly_rev['tot_pct_change'].iloc[i]:.2f}%"   # the actual % value, formatted
    ax.text(x_pos, y_tip, label, ha='center', va='bottom', fontsize=9)    # forces python to write on 2nd axis

plt.tight_layout()
plt.show
```

![Objective 2: Growth Trends](./3_month_on_month_revenue_trend.png)

### **Insight:**

**Olist continues to grow with upward trend month on month with deceleration on the last 3 months; Cross-Selling Lower-Volume Categories is the Next Growth Lever**. While total revenue shows a strong historical upward trend, growth momentum has severely decelerated over the last three months (June–August 2018). Month-over-month growth plummeted from a peak of ~26% in early 2018 to just 4.18% in August, indicating market saturation in the core categories. Because our previous analysis proved that top categories (like Health & Beauty) are driven by strong product-market fit and inelastic consumer preference, discounting these core items will only erode profit margins without significantly driving new volume. The stagnation proves that Olist cannot rely solely on its "Cash Cow" categories for future growth. We must unlock value in lower-volume categories where demand is more elastic and susceptible to impulse buying. Implement a Cross-Subsidization and Bundling Strategy. Use the healthy, stable margins from the top 5 high-volume categories to fund targeted promotions (e.g., "Buy a Health & Beauty item, get 20% off a lower-volume Home & Decor item"). This does not devalue the core products; instead, it increases Average Order Value (AOV), triggers impulse purchases in untapped categories, and maximizes Customer Lifetime Value (CLV) by expanding the buyer's relationship with the platform.

🚚 **Objective 3 (Logistics Efficiency):** Measure the accuracy of logistics promise

```Python
df['timedelta_delivery'] = (df['order_delivered_customer_date'] - df['order_estimated_delivery_date']).dt.days
df['actual_received_days'] = (df['order_delivered_customer_date'] - df['order_purchase_timestamp']).dt.days
df['estimated_received_days'] = (df['order_estimated_delivery_date'] - df['order_purchase_timestamp']).dt.days

monthly_delivery_time = df.groupby('months_of_orders').agg(
    avg_timedelta = ('timedelta_delivery', 'median'),
    avg_actual_received_days = ('actual_received_days', 'median'),
    avg_estimated_received_date = ('estimated_received_days', 'median'),
    product_sold = ('months_of_orders', 'count')).sort_values('months_of_orders').reset_index()

monthly_delivery_time['time_pct_change'] = monthly_delivery_time['avg_actual_received_days'].pct_change()*100

monthly_delivery_time['months_of_orders'] = monthly_delivery_time["months_of_orders"].astype(str)

monthly_delivery_time
```

<div>
<style scoped>
    .dataframe tbody tr th:only-of-type {
        vertical-align: middle;
    }

    .dataframe tbody tr th {
        vertical-align: top;
    }

    .dataframe thead th {
        text-align: right;
    }

</style>
<table border="1" class="dataframe">
  <thead>
    <tr style="text-align: right;">
      <th></th>
      <th>months_of_orders</th>
      <th>avg_timedelta</th>
      <th>avg_actual_received_days</th>
      <th>avg_estimated_received_date</th>
      <th>product_sold</th>
      <th>time_pct_change</th>
    </tr>
  </thead>
  <tbody>
    <tr>
      <th>0</th>
      <td>2016-09</td>
      <td>36.0</td>
      <td>54.0</td>
      <td>18.0</td>
      <td>3</td>
      <td>NaN</td>
    </tr>
    <tr>
      <th>1</th>
      <td>2016-10</td>
      <td>-40.0</td>
      <td>17.5</td>
      <td>54.0</td>
      <td>306</td>
      <td>-67.592593</td>
    </tr>
    <tr>
      <th>2</th>
      <td>2016-12</td>
      <td>-22.0</td>
      <td>4.0</td>
      <td>26.0</td>
      <td>1</td>
      <td>-77.142857</td>
    </tr>
    <tr>
      <th>3</th>
      <td>2017-01</td>
      <td>-29.0</td>
      <td>10.0</td>
      <td>38.0</td>
      <td>896</td>
      <td>150.000000</td>
    </tr>
    <tr>
      <th>4</th>
      <td>2017-02</td>
      <td>-20.0</td>
      <td>11.0</td>
      <td>30.0</td>
      <td>1785</td>
      <td>10.000000</td>
    </tr>
    <tr>
      <th>5</th>
      <td>2017-03</td>
      <td>-14.0</td>
      <td>10.0</td>
      <td>22.0</td>
      <td>2835</td>
      <td>-9.090909</td>
    </tr>
    <tr>
      <th>6</th>
      <td>2017-04</td>
      <td>-14.0</td>
      <td>12.0</td>
      <td>25.0</td>
      <td>2469</td>
      <td>20.000000</td>
    </tr>
    <tr>
      <th>7</th>
      <td>2017-05</td>
      <td>-14.0</td>
      <td>9.0</td>
      <td>23.0</td>
      <td>3896</td>
      <td>-25.000000</td>
    </tr>
    <tr>
      <th>8</th>
      <td>2017-06</td>
      <td>-13.0</td>
      <td>10.0</td>
      <td>23.0</td>
      <td>3425</td>
      <td>11.111111</td>
    </tr>
    <tr>
      <th>9</th>
      <td>2017-07</td>
      <td>-13.0</td>
      <td>10.0</td>
      <td>22.0</td>
      <td>4310</td>
      <td>0.000000</td>
    </tr>
    <tr>
      <th>10</th>
      <td>2017-08</td>
      <td>-14.0</td>
      <td>9.0</td>
      <td>22.0</td>
      <td>4713</td>
      <td>-10.000000</td>
    </tr>
    <tr>
      <th>11</th>
      <td>2017-09</td>
      <td>-12.0</td>
      <td>10.0</td>
      <td>22.0</td>
      <td>4647</td>
      <td>11.111111</td>
    </tr>
    <tr>
      <th>12</th>
      <td>2017-10</td>
      <td>-12.0</td>
      <td>10.0</td>
      <td>22.0</td>
      <td>5146</td>
      <td>0.000000</td>
    </tr>
    <tr>
      <th>13</th>
      <td>2017-11</td>
      <td>-10.0</td>
      <td>12.0</td>
      <td>22.0</td>
      <td>8355</td>
      <td>20.000000</td>
    </tr>
    <tr>
      <th>14</th>
      <td>2017-12</td>
      <td>-14.0</td>
      <td>13.0</td>
      <td>27.0</td>
      <td>6044</td>
      <td>8.333333</td>
    </tr>
    <tr>
      <th>15</th>
      <td>2018-01</td>
      <td>-14.0</td>
      <td>11.0</td>
      <td>25.0</td>
      <td>7814</td>
      <td>-15.384615</td>
    </tr>
    <tr>
      <th>16</th>
      <td>2018-02</td>
      <td>-10.0</td>
      <td>14.0</td>
      <td>24.0</td>
      <td>7387</td>
      <td>27.272727</td>
    </tr>
    <tr>
      <th>17</th>
      <td>2018-03</td>
      <td>-8.0</td>
      <td>13.0</td>
      <td>21.0</td>
      <td>7882</td>
      <td>-7.142857</td>
    </tr>
    <tr>
      <th>18</th>
      <td>2018-04</td>
      <td>-13.0</td>
      <td>9.0</td>
      <td>23.0</td>
      <td>7307</td>
      <td>-30.769231</td>
    </tr>
    <tr>
      <th>19</th>
      <td>2018-05</td>
      <td>-12.0</td>
      <td>9.0</td>
      <td>21.0</td>
      <td>7686</td>
      <td>0.000000</td>
    </tr>
    <tr>
      <th>20</th>
      <td>2018-06</td>
      <td>-19.0</td>
      <td>7.0</td>
      <td>27.0</td>
      <td>6846</td>
      <td>-22.222222</td>
    </tr>
    <tr>
      <th>21</th>
      <td>2018-07</td>
      <td>-11.0</td>
      <td>7.0</td>
      <td>19.0</td>
      <td>6285</td>
      <td>0.000000</td>
    </tr>
    <tr>
      <th>22</th>
      <td>2018-08</td>
      <td>-7.0</td>
      <td>7.0</td>
      <td>13.0</td>
      <td>7016</td>
      <td>0.000000</td>
    </tr>
  </tbody>
</table>
</div>
In terms of average actual delivered days, delivery time continue getting ahead of estimated delivery time month on month showing positive signs that Olist can maintain its accuracy

```Python
sns.set_theme(style = 'ticks') # Applies a clean, academic style with small ticks on the axes
fig, ax = plt.subplots(figsize=(16, 8)) # Creates the canvas (fig) and the specific drawing area (ax)

sns.lineplot(data=monthly_delivery_time, x= 'months_of_orders', y= 'avg_actual_received_days',marker="o", ax=ax) # need to determine ax for despine to work
sns.despine(ax=ax) # Removes the top and right borders (called "spines") of the chart.

plt.title('Olist Actual Delivery Trend Month to Month', fontsize=16, pad=20)
plt.ylabel('Days')
plt.xlabel('Period')
plt.xticks(ticks= range(0, len(monthly_rev), 3),
           rotation= 45, ha='right')

for i in range(len(monthly_delivery_time)):
    x_pos = i
    y_tip = monthly_delivery_time['avg_actual_received_days'].iloc[i] * 1.02
    label = f"{monthly_delivery_time['time_pct_change'].iloc[i]:.2f}%"
    ax.text(x_pos, y_tip, label, ha='center', va='bottom', fontsize=9)

plt.tight_layout()
plt.show
```

![Objective 3: Delivery Time Trend](./4_actual_delivery_trend_month_to_month.png)

### **Insight:**

**Logistics Maturity Achieved; Strategic Pivot Required to Reverse Logistics and Quality Control**. Olist’s actual delivery time has drastically improved, stabilizing at an optimal ~6-7 days by mid-2018, down from a highly volatile 50+ days in late 2016. The logistics network has successfully scaled to meet order volume. Olist has achieved operational maturity in last-mile delivery. Fast shipping is no longer a competitive differentiator; it is now a baseline customer expectation (an "Order Qualifier"). Because the speed problem is solved, the primary risk to customer satisfaction and brand reputation has shifted from late deliveries to product dissatisfaction and poor post-purchase support. Shift strategic investment from logistics speed optimization to Reverse Logistics (Returns Management) and Seller Quality Control. Implement a streamlined, frictionless returns process to build trust, and enforce stricter Seller SLAs regarding product packaging and quality assurance to ensure the fast delivery doesn't result in damaged or incorrect goods.

## 🚀 Actionable Recommendations

1. **Revenue Improvement:** focus on supplier negotiation and bulk-purchasing discounts to improve unit economics. As the top categories can improve in profit, company can try to subsidize other selected lower revenue volume categories to trigger consumer impulse buying to trigger more buying volume..
2. **Logistics:** Shift strategic investment from logistics speed optimization to Reverse Logistics (Returns Management) and Seller Quality Control. Implement a streamlined, frictionless returns process to build trust, and enforce stricter Seller SLAs regarding product packaging and quality assurance to ensure the fast delivery doesn't result in damaged or incorrect goods.
3. **Marketing:** unlock value in lower-volume categories where demand is more elastic and susceptible to impulse buying. Implement a Cross-Subsidization and Bundling Strategy. Use the healthy, stable margins from the top 5 high-volume categories to fund targeted promotions (e.g., "Buy a Health & Beauty item, get 20% off a lower-volume Home & Decor item"). This does not devalue the core products; instead, it increases Average Order Value (AOV), triggers impulse purchases in untapped categories, and maximizes Customer Lifetime Value (CLV) by expanding the buyer's relationship with the platform.

## 📂 Repository Structure

-**`notebooks/`**: Step-by-step exploratory data analysis (EDA) and business storytelling.

- `olist_data_cleaning.ipynb`: Handling missing values, standardizing timestamps, and making sense of data.
- `olist_eda.ipynb`: exploratory analysis over the data (top 10 product with highest revenue vs top 10 product with highest average price, AOV Month on Month, and distribution of average delivery time).
- `olist_analysis_chart.ipynb`: analysis based on objective (top revenue product categories, correlation between price and number of product sold, revenue month on month, actual received date vs estimated delivery date).

-**`src/`**: Modularized Python scripts containing reusable functions for data processing and visualization.

- `visualizations.py`: Custom Matplotlib/Seaborn styling and auto-labeling functions. This eliminates repetitive code (adhering to the DRY principle), ensures consistent chart formatting across the project, and reduces maintenance time by allowing global style updates in a single file.
- `data_processing.py`: _(To be added)_ Functions for calculating business metrics like RFM (Recency, Frequency, Monetary), volumetric weight, and delivery efficiency.

-**`data/`**: Raw and processed datasets. _(Excluded from this repository via `.gitignore` to keep the codebase lightweight and fast.)_

- 📥 **How to get the data:** Download the free "Brazilian E-Commerce Public Dataset by Olist" from Kaggle [here](https://www.kaggle.com/datasets/olistbr/brazilian-ecommerce). Once downloaded, place the CSV files inside the `data/` folder on your local machine.

## 🏃 How to Run Locally

### Prerequisites

Ensure you have [Python 3.8+](https://www.python.org/downloads/) and [Git](https://git-scm.com/) installed on your machine.

### Step-by-Step Instructions

1. **Clone the repository:**

   ```bash
   git clone https://github.com/manoa-gg/olist-ecommerce-analysis.git
   cd olist-ecommerce-analysis
   ```

2. **Create the virtual environment:**

   ```bash
   python -m venv venv
   ```

3. **Activate the environment:**

   ```bash
   # For Windows:
   venv\Scripts\activate
   # For Mac/Linux:
   source venv/bin/activate
   ```

4. **Install Dependencies:**

   ```bash
   pip install -r requirements.txt
   ```

5. **Download the dataset:**
   1. Download the Brazilian E-Commerce Public Dataset by Olist from Kaggle.
   2. Extract the .zip file.
   3. Move all the .csv files into the data/raw/ folder in this project.

6. **Run the notebooks:**
   ```bash
   jupyter notebook
   ```

   - notebooks/olist_data_cleaning.ipynb (Prepares the data)
   - notebooks/olist_EDA.ipynb (Exploratory Data Analysis)
   - notebooks/olist_analysis_chart.ipynb (Analysis and plotting)
