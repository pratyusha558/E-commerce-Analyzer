
import streamlit as st
import pandas as pd

# --------------------------------
# 1. PAGE CONFIGURATION
# --------------------------------

st.set_page_config(
    page_title="E-commerce Analysis",
    layout="wide"
)

st.title("Brazilian E-commerce Analysis")
st.caption(
    "Business Performance Dashboard | Olist E-commerce Dataset"
)

st.sidebar.title("Olist Analytics")
st.sidebar.write("Explore business performance and customer behavior.")


# --------------------------------
# 2. LOAD DATASETS
# --------------------------------

orders = pd.read_csv("data/raw/olist_orders_dataset.csv")
customers = pd.read_csv("data/raw/olist_customers_dataset.csv")
order_items = pd.read_csv("data/raw/olist_order_items_dataset.csv")
products = pd.read_csv("data/raw/olist_products_dataset.csv")
payments = pd.read_csv("data/raw/olist_order_payments_dataset.csv")

category_translation = pd.read_csv(
    "data/raw/product_category_name_translation.csv"
)


# --------------------------------
# 3. SIDEBAR FILTERS
# --------------------------------

# Order status filter
status_options = ["All"] + sorted(
    orders["order_status"].dropna().unique().tolist()
)

selected_status = st.sidebar.selectbox(
    "Select Order Status",
    status_options
)

if selected_status == "All":
    filtered_orders = orders.copy()
else:
    filtered_orders = orders[
        orders["order_status"] == selected_status
    ]


# Customer state filter
customer_states = ["All"] + sorted(
    customers["customer_state"].dropna().unique().tolist()
)

selected_state = st.sidebar.selectbox(
    "Select Customer State",
    customer_states
)

if selected_state == "All":
    filtered_customers = customers.copy()
else:
    filtered_customers = customers[
        customers["customer_state"] == selected_state
    ]


# --------------------------------
# 4. CUSTOMER ANALYSIS
# --------------------------------

customer_orders = orders.merge(
    customers[["customer_id", "customer_unique_id"]],
    on="customer_id",
    how="left"
)

filtered_customer_orders = customer_orders.merge(
    filtered_customers[["customer_id", "customer_unique_id"]],
    on=["customer_id", "customer_unique_id"],
    how="inner"
)

filtered_frequency = (
    filtered_customer_orders.groupby("customer_unique_id")["order_id"]
    .nunique()
)

filtered_distribution = (
    filtered_frequency.value_counts().sort_index()
)

filtered_repeat_rate = (
    (filtered_frequency > 1).mean() * 100
    if len(filtered_frequency) > 0 else 0
)


# --------------------------------
# 5. SALES ANALYSIS
# --------------------------------

monthly_sales = order_items.merge(
    orders[["order_id", "order_purchase_timestamp"]],
    on="order_id",
    how="left"
)

monthly_sales["order_purchase_timestamp"] = pd.to_datetime(
    monthly_sales["order_purchase_timestamp"]
)

monthly_sales["year_month"] = (
    monthly_sales["order_purchase_timestamp"].dt.to_period("M")
)

# Date range filter
min_date = monthly_sales["order_purchase_timestamp"].min().date()
max_date = monthly_sales["order_purchase_timestamp"].max().date()

date_range = st.sidebar.date_input(
    "Select Sales Date Range",
    value=(min_date, max_date),
    min_value=min_date,
    max_value=max_date
)

if len(date_range) == 2:
    start_date, end_date = date_range

    filtered_sales = monthly_sales[
        monthly_sales["order_purchase_timestamp"].dt.date.between(
            start_date, end_date
        )
    ]
else:
    filtered_sales = monthly_sales.copy()


# Monthly revenue
filtered_monthly_revenue = (
    filtered_sales.groupby("year_month")["price"].sum()
)


# Category revenue for selected date range
sales_products = filtered_sales.merge(
    products[["product_id", "product_category_name"]],
    on="product_id",
    how="left"
)

sales_products = sales_products.merge(
    category_translation,
    on="product_category_name",
    how="left"
)

category_revenue = (
    sales_products.groupby("product_category_name_english")["price"]
    .sum()
    .sort_values(ascending=False)
)


# --------------------------------
# 6. OVERVIEW KPIs
# --------------------------------

total_orders = filtered_orders["order_id"].nunique()

filtered_order_items = order_items[
    order_items["order_id"].isin(filtered_orders["order_id"])
]

total_revenue = filtered_order_items["price"].sum()

total_customers = (
    filtered_customers["customer_unique_id"].nunique()
)

delivery_rate = (
    (filtered_orders["order_status"] == "delivered").mean() * 100
    if len(filtered_orders) > 0 else 0
)


# --------------------------------
# 7. DELIVERY ANALYSIS
# --------------------------------

orders["order_delivered_customer_date"] = pd.to_datetime(
    orders["order_delivered_customer_date"]
)

orders["order_estimated_delivery_date"] = pd.to_datetime(
    orders["order_estimated_delivery_date"]
)

orders["delivery_delay"] = (
    orders["order_delivered_customer_date"]
    - orders["order_estimated_delivery_date"]
).dt.days

orders["delivery_status"] = orders["delivery_delay"].apply(
    lambda x: (
        "Late" if x > 0
        else "Early" if x < 0
        else "On Time" if pd.notna(x)
        else None
    )
)

delivery_distribution = (
    orders["delivery_status"].value_counts(normalize=True) * 100
)


# --------------------------------
# 8. PAYMENT ANALYSIS
# --------------------------------

payment_distribution = payments["payment_type"].value_counts()


# --------------------------------
# 9. DASHBOARD TABS
# --------------------------------

tab1, tab2, tab3, tab4, tab5 = st.tabs([
    "Overview",
    "Sales",
    "Customers",
    "Delivery",
    "Payments"
])


# --------------------------------
# TAB 1: OVERVIEW
# --------------------------------

with tab1:

    st.subheader("Business Overview")

    col1, col2, col3, col4 = st.columns(4)

    col1.metric("Total Orders", f"{total_orders:,}")

    col2.metric(
        "Gross Product Revenue",
        f"R$ {total_revenue:,.2f}"
    )

    col3.metric("Unique Customers", f"{total_customers:,}")

    col4.metric("Delivery Rate", f"{delivery_rate:.2f}%")


# --------------------------------
# TAB 2: SALES
# --------------------------------

with tab2:

    st.subheader("Sales Performance")

    col1, col2 = st.columns(2)

    col1.metric(
        "Revenue in Selected Period",
        f"R$ {filtered_sales['price'].sum():,.2f}"
    )

    col2.metric(
        "Items Sold",
        f"{len(filtered_sales):,}"
    )

    st.subheader("Monthly Gross Product Revenue")

    st.line_chart(filtered_monthly_revenue)

    st.subheader("Top 10 Product Categories by Revenue")

    st.bar_chart(category_revenue.head(10))


# --------------------------------
# TAB 3: CUSTOMERS
# --------------------------------

with tab3:

    st.subheader("Customer Analysis")

    col1, col2 = st.columns(2)

    col1.metric(
        "Unique Customers",
        f"{total_customers:,}"
    )

    col2.metric(
        "Repeat Customer Rate",
        f"{filtered_repeat_rate:.2f}%"
    )

    st.subheader("Customer Purchase Frequency")

    st.bar_chart(filtered_distribution)


# --------------------------------
# TAB 4: DELIVERY
# --------------------------------

with tab4:

    st.subheader("Delivery Performance")

    st.bar_chart(delivery_distribution)


# --------------------------------
# TAB 5: PAYMENTS
# --------------------------------

with tab5:

    st.subheader("Payment Method Distribution")

    st.bar_chart(payment_distribution)
