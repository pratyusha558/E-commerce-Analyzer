# Brazilian E-commerce Data Analysis

An exploratory data analysis and interactive business dashboard built using the **Brazilian E-Commerce Public Dataset by Olist**.

## Project Overview

This project analyzes e-commerce data to understand business performance, customer purchasing behavior, product sales, payment preferences, and delivery performance.

The goal is to turn raw e-commerce data into useful business insights that can support better decision-making.

## Dataset

**Source:** [Brazilian E-Commerce Public Dataset by Olist – Kaggle](https://www.kaggle.com/datasets/olistbr/brazilian-ecommerce)

The dataset contains information about:
- Customers
- Orders
- Order items
- Products
- Sellers
- Payments
- Reviews
- Geolocation
- Product category translations

## Tools and Technologies

- Python
- Pandas
- NumPy
- Matplotlib
- Seaborn
- Streamlit
- Jupyter Notebook

## Business Questions Explored

1. What is the overall order delivery rate?
2. Which product categories generate the highest revenue?
3. How frequently do customers make repeat purchases?
4. Which payment methods are most commonly used?
5. How does delivery performance relate to customer review scores?
6. Which customer states experience higher late-delivery rates?
7. How does revenue change over time?

## Key Findings

- **Order delivery:** Approximately 97% of orders were delivered.
- **Customer retention:** The repeat customer rate was approximately 3.27%.
- **Revenue:** Gross product revenue was approximately R$13.59 million.
- **Product categories:** Health & Beauty generated the highest revenue, while Bed & Bath Table had the highest number of items sold.
- **Payment preferences:** Credit cards accounted for approximately 73.92% of payment records.
- **Delivery performance:** Early deliveries were associated with higher average review scores than late deliveries.

## Interactive Dashboard

The project includes a Streamlit dashboard with five sections:

1. **Overview** – Key business performance metrics.
2. **Sales** – Monthly revenue and product category performance.
3. **Customers** – Customer purchase frequency and repeat customer rate.
4. **Delivery** – Delivery performance distribution.
5. **Payments** – Payment method distribution.

The dashboard also includes filters for order status, customer state, and sales date range.

## Project Structure

```text
ecommerce-analysis/
│
├── data/
│   ├── raw/
│   └── processed/
│
├── notebooks/
│   └── 01_data_understanding.ipynb
│
├── visualizations/
├── reports/
├── app.py
├── requirements.txt
└── README.md
```

## How to Run the Project

### 1. Clone the repository

```bash
git clone YOUR_GITHUB_REPOSITORY_URL
cd ecommerce-analysis
```

### 2. Create and activate a virtual environment

```bash
python -m venv venv
```

Windows:

```bash
venv\Scripts\activate
```

### 3. Install dependencies

```bash
pip install -r requirements.txt
```

### 4. Add the dataset

Download the Olist dataset from Kaggle and place the CSV files inside:

```text
data/raw/
```

### 5. Run the dashboard

```bash
streamlit run app.py
```

## Limitations

- The dataset does not contain actual business costs, so profit cannot be calculated accurately.
- Revenue represents gross product sales, not net profit.
- Observed relationships between delivery performance and review scores do not establish causation.

## Conclusion

This project demonstrates how Python-based data analysis can uncover patterns in customer behavior, sales, and delivery performance, and how those findings can be presented through an interactive dashboard.

## Deployed Link

https://e-commerce-analyzer-czbjbfywkjdvqbxr52qfzz.streamlit.app/