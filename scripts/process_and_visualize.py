import os
import pandas as pd


MASTER_CSV = os.path.join('..', 'Bright_Coffee_Shop_Analysis_-_Case_Study_1.csv')


def ensure_dirs():
    os.makedirs('data', exist_ok=True)
    os.makedirs('images', exist_ok=True)


def load_master():
    path = os.path.join(os.path.dirname(__file__), MASTER_CSV)
    if not os.path.exists(path):
        raise FileNotFoundError(f"Master CSV not found at {path}")
    df = pd.read_csv(path)
    return df


def prepare_datetime(df):
    # combine transaction_date and transaction_time if both exist
    if 'transaction_date' in df.columns:
        df['transaction_date'] = pd.to_datetime(df['transaction_date'], errors='coerce')
    if 'transaction_time' in df.columns:
        # if transaction_time is time-only, combine with date
        try:
            df['transaction_time'] = pd.to_datetime(df['transaction_time'], errors='coerce').dt.time
        except Exception:
            pass
    if 'transaction_date' in df.columns and 'transaction_time' in df.columns:
        parsed_time = pd.to_datetime(df['transaction_time'], format='%H:%M:%S', errors='coerce').dt.time
        df['transaction_timestamp'] = pd.to_datetime(
            df['transaction_date'].dt.strftime('%Y-%m-%d') + ' ' + parsed_time.astype(str),
            errors='coerce',
        )
    else:
        df['transaction_timestamp'] = pd.to_datetime(df.get('transaction_timestamp', None), errors='coerce')
    return df


def write_revenue_by_store(df):
    df['revenue'] = df['transaction_qty'] * df['unit_price']
    out = df.groupby('store_location', dropna=False)['revenue'].sum().reset_index()
    out = out.rename(columns={'revenue': 'Revenue'})
    out.to_csv('data/revenue_by_store.csv', index=False)


def write_sales_by_hour(df):
    df = df.copy()
    if 'transaction_timestamp' not in df.columns:
        df['transaction_timestamp'] = pd.to_datetime(df.get('transaction_time', None), errors='coerce')
    df['transaction_timestamp'] = pd.to_datetime(df['transaction_timestamp'], errors='coerce')
    df['sales_per_hour'] = df['transaction_timestamp'].dt.floor('h')
    df['total_sales'] = df['transaction_qty'] * df['unit_price']
    out = df.groupby('sales_per_hour').agg(total_sales=('total_sales', 'sum'), total_transaction=('transaction_id', 'nunique' if 'transaction_id' in df.columns else 'count')).reset_index()
    out.to_csv('data/sales_by_hour.csv', index=False)


def write_revenue_by_category(df):
    df['revenue'] = df['transaction_qty'] * df['unit_price']
    out = df.groupby('product_category', dropna=False)['revenue'].sum().reset_index()
    out = out.rename(columns={'revenue': 'Revenue_per_product_category', 'product_category': 'product_category'})
    out.to_csv('data/revenue_by_category.csv', index=False)


def write_top_products(df):
    df['total_sales'] = df['transaction_qty'] * df['unit_price']
    out = df.groupby('product_type', dropna=False).agg(total_qty=('transaction_qty', 'sum'), total_sales=('total_sales', 'sum')).reset_index()
    out.to_csv('data/top_products.csv', index=False)


def write_weekday_vs_weekend(df):
    if 'transaction_date' not in df.columns:
        df['transaction_date'] = pd.to_datetime(df.get('transaction_timestamp', None))
    df['dayofweek'] = df['transaction_date'].dt.dayofweek
    df['day_type'] = df['dayofweek'].apply(lambda d: 'weekend' if d >= 5 else 'weekday')
    df['revenue'] = df['transaction_qty'] * df['unit_price']
    out = df.groupby('day_type')['revenue'].sum().reset_index().rename(columns={'revenue': 'tottal_sales'})
    out.to_csv('data/weekday_vs_weekend.csv', index=False)


def write_qty_revenue_by_segment(df):
    df['revenue'] = df['transaction_qty'] * df['unit_price']
    out = df.groupby(['store_location', 'product_category'], dropna=False).agg(
        total_qty=('transaction_qty', 'sum'),
        total_revenue=('revenue', 'sum')
    ).reset_index()
    out.to_csv('data/qty_revenue_by_segment.csv', index=False)


def main():
    ensure_dirs()
    df = load_master()
    df = prepare_datetime(df)
    # Ensure numeric types
    df['transaction_qty'] = pd.to_numeric(df['transaction_qty'], errors='coerce').fillna(0)
    df['unit_price'] = pd.to_numeric(df['unit_price'], errors='coerce').fillna(0.0)

    write_revenue_by_store(df)
    write_sales_by_hour(df)
    write_revenue_by_category(df)
    write_top_products(df)
    write_weekday_vs_weekend(df)
    write_qty_revenue_by_segment(df)

    # import visualize module and run it
    import visualize
    visualize.plot_revenue_by_store()
    visualize.plot_sales_by_hour()
    visualize.plot_revenue_by_category()
    visualize.plot_top_products()
    visualize.plot_weekday_vs_weekend()
    visualize.plot_quantity_vs_revenue()
    print('Processing and visualization complete. CSVs in data/ and images/ updated.')


if __name__ == '__main__':
    main()
