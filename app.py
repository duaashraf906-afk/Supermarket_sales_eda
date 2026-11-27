import matplotlib.pyplot as plt
import pandas as pd
import seaborn as sns
import streamlit as st

st.set_page_config(page_title='Supermarket Sales Dashboard', layout='wide')
st.title('Supermarket Sales EDA Dashboard')
st.write(
    'Interactive exploration of transactions, spending, product lines, and ratings.'
)


@st.cache_data
def load_data():
  df = pd.read_csv('supermarket_sales.csv')
  df.columns = df.columns.str.strip()
  return df


df = load_data()

st.sidebar.header('Filter Data')
branches = sorted(df['Branch'].dropna().unique())
selected_branches = st.sidebar.multiselect(
    'Select Branch', branches, default=branches
)

product_lines = sorted(df['Product line'].dropna().unique())
selected_products = st.sidebar.multiselect(
    'Select Product Line', product_lines, default=product_lines
)

filtered_df = df[
    df['Branch'].isin(selected_branches)
    & df['Product line'].isin(selected_products)
]

col1, col2, col3, col4 = st.columns(4)
col1.metric('Total Transactions', len(filtered_df))
col2.metric('Total Sales', f"{filtered_df['Total'].sum():,.2f}")
col3.metric('Average Bill (Total)', f"{filtered_df['Total'].mean():.2f}")
col4.metric('Average Rating', f"{filtered_df['Rating'].mean():.2f}")

st.markdown('---')

st.subheader('1. Average Total Bill by Product Line')
prod_avg = (
    filtered_df.groupby('Product line')['Total']
    .mean()
    .sort_values(ascending=False)
)
fig1, ax1 = plt.subplots(figsize=(8, 4))
sns.barplot(
    x=prod_avg.values, y=prod_avg.index, ax=ax1, color='steelblue', errorbar=None
)
ax1.set_xlabel('Average Total')
ax1.set_ylabel('Product line')
st.pyplot(fig1)

st.subheader('2. Quantity vs Total Bill')
fig2, ax2 = plt.subplots(figsize=(8, 4))
sns.scatterplot(
    data=filtered_df, x='Quantity', y='Total', ax=ax2, color='teal', alpha=0.6
)
ax2.set_xlabel('Quantity')
ax2.set_ylabel('Total')
st.pyplot(fig2)

st.subheader('3. Average Total by Branch and Customer Type')
fig3, ax3 = plt.subplots(figsize=(8, 4))
sns.barplot(
    data=filtered_df,
    x='Branch',
    y='Total',
    hue='Customer type',
    errorbar=None,
    ax=ax3,
)
ax3.set_xlabel('Branch')
ax3.set_ylabel('Average Total')
st.pyplot(fig3)