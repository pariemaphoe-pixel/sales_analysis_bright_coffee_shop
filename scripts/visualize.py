import os
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

sns.set(style="whitegrid")

os.makedirs('images', exist_ok=True)

def plot_revenue_by_store():
    fp = 'data/revenue_by_store.csv'
    if not os.path.exists(fp):
        print(f"Missing {fp}")
        return
    df = pd.read_csv(fp)
    df = df.sort_values('Revenue', ascending=False)
    plt.figure(figsize=(10,6))
    sns.barplot(data=df, x='Revenue', y='store_location', palette='viridis')
    plt.title('Revenue by Store')
    plt.tight_layout()
    plt.savefig('images/revenue_by_store.png')
    plt.close()

def plot_sales_by_hour():
    fp = 'data/sales_by_hour.csv'
    if not os.path.exists(fp):
        print(f"Missing {fp}")
        return
    df = pd.read_csv(fp)
    # try to coerce to datetime
    if 'sales_per_hour' in df.columns:
        df['sales_per_hour'] = pd.to_datetime(df['sales_per_hour'], errors='coerce')
        df = df.sort_values('sales_per_hour')
    plt.figure(figsize=(12,5))
    sns.lineplot(data=df, x='sales_per_hour', y='total_sales', marker='o')
    plt.xticks(rotation=45)
    plt.title('Sales by Hour')
    plt.tight_layout()
    plt.savefig('images/sales_by_hour.png')
    plt.close()

def plot_revenue_by_category():
    fp = 'data/revenue_by_category.csv'
    if not os.path.exists(fp):
        print(f"Missing {fp}")
        return
    df = pd.read_csv(fp)
    df = df.sort_values('Revenue_per_product_category', ascending=False)
    plt.figure(figsize=(10,6))
    sns.barplot(data=df, x='Revenue_per_product_category', y='product_category', palette='magma')
    plt.title('Revenue by Product Category')
    plt.tight_layout()
    plt.savefig('images/revenue_by_category.png')
    plt.close()

def plot_top_products():
    fp = 'data/top_products.csv'
    if not os.path.exists(fp):
        print(f"Missing {fp}")
        return
    df = pd.read_csv(fp)
    df = df.sort_values('total_sales', ascending=False).head(15)
    plt.figure(figsize=(10,8))
    sns.barplot(data=df, x='total_sales', y='product_type', palette='cubehelix')
    plt.title('Top Products by Revenue (Top 15)')
    plt.tight_layout()
    plt.savefig('images/top_products.png')
    plt.close()

def plot_weekday_vs_weekend():
    fp = 'data/weekday_vs_weekend.csv'
    if not os.path.exists(fp):
        print(f"Missing {fp}")
        return
    df = pd.read_csv(fp)
    plt.figure(figsize=(6,4))
    sns.barplot(data=df, x='day_type', y='tottal_sales', palette='pastel')
    plt.title('Weekday vs Weekend Sales')
    plt.tight_layout()
    plt.savefig('images/weekday_vs_weekend.png')
    plt.close()


def plot_quantity_vs_revenue():
    fp = 'data/qty_revenue_by_segment.csv'
    if not os.path.exists(fp):
        print(f"Missing {fp}")
        return
    df = pd.read_csv(fp)
    if df.empty:
        print('No segment data to plot.')
        return
    df = df.sort_values('total_revenue', ascending=False)
    corr = df[['total_qty', 'total_revenue']].corr().iloc[0,1]
    plt.figure(figsize=(10,6))
    sns.scatterplot(data=df, x='total_qty', y='total_revenue')
    plt.title(f'Quantity vs Revenue by Store and Category (corr={corr:.2f})')
    plt.xlabel('Total Quantity Sold')
    plt.ylabel('Total Revenue')
    plt.tight_layout()
    plt.savefig('images/quantity_vs_revenue.png')
    plt.close()


if __name__ == '__main__':
    plot_revenue_by_store()
    plot_sales_by_hour()
    plot_revenue_by_category()
    plot_top_products()
    plot_weekday_vs_weekend()
    plot_quantity_vs_revenue()
    print('Visualizations generated in images/ (if corresponding CSVs were found).')
