import streamlit as st
import pandas as pd

st.title("Amazon Sales Dashboard")

df = pd.read_excel("amazon - Copy.xlsx")

total_sales = df['TotalAmount'].sum()
total_orders = df['OrderID'].nunique()

st.metric("Total Sales", f"{total_sales:,.2f}")
st.metric("Total Orders", total_orders)

state_sales = df.groupby('State')['TotalAmount'].sum()

st.subheader("Sales by State")
st.bar_chart(state_sales)

category_sales = df.groupby('Category')['TotalAmount'].sum()

st.subheader("Category Sales")
st.write(category_sales)
category_sales = df.groupby('Category')['TotalAmount'].sum()

st.subheader("Category Wise Sales")
st.bar_chart(category_sales)