from pathlib import Path
import numpy as np
import pandas as pd


def generate_retail_tables(n_customers: int = 1200, n_orders: int = 6200, seed: int = 42):
    """Generate customers and orders tables with realistic data-quality issues for auditing."""
    rng = np.random.default_rng(seed)

    regions = ["Gauteng", "Western Cape", "KwaZulu-Natal", "Eastern Cape", "Free State"]
    channels = ["Web", "Mobile App", "Store", "Marketplace"]
    categories = [
        ("Electronics", 1450.0),
        ("Home & Kitchen", 680.0),
        ("Apparel", 420.0),
        ("Beauty & Personal Care", 310.0),
        ("Groceries & Pantry", 190.0),
    ]

    # 1. Customers table
    customer_ids = [f"CUST-{i:04d}" for i in range(1, n_customers + 1)]
    signup_dates = pd.to_datetime("2024-01-01") + pd.to_timedelta(
        rng.integers(0, 640, size=n_customers), unit="D"
    )
    customers_df = pd.DataFrame({
        "customer_id": customer_ids,
        "region": rng.choice(regions, size=n_customers, p=[0.36, 0.24, 0.18, 0.12, 0.10]),
        "acquisition_channel": rng.choice(channels, size=n_customers, p=[0.35, 0.30, 0.20, 0.15]),
        "signup_date": signup_dates.strftime("%Y-%m-%d"),
    })

    # Inject customer quality issues (missing region, inconsistent casing, duplicate customer row)
    missing_reg_idx = rng.choice(n_customers, size=24, replace=False)
    customers_df.loc[missing_reg_idx, "region"] = None

    casing_idx = rng.choice(n_customers, size=35, replace=False)
    customers_df.loc[casing_idx, "region"] = customers_df.loc[casing_idx, "region"].astype(str).str.lower()

    dup_cust_rows = customers_df.sample(n=15, random_state=seed)
    customers_df = pd.concat([customers_df, dup_cust_rows], ignore_index=True)

    # 2. Orders table (6,200+ rows across 2025-2026)
    order_cust_ids = rng.choice(
        customer_ids,
        size=n_orders,
        p=np.linspace(1.6, 0.4, n_customers) / np.linspace(1.6, 0.4, n_customers).sum(),
    )
    cat_choices = rng.integers(0, len(categories), size=n_orders)
    order_categories = [categories[i][0] for i in cat_choices]
    base_prices = np.array([categories[i][1] for i in cat_choices])

    order_dates = pd.to_datetime("2025-01-01") + pd.to_timedelta(
        rng.integers(0, 700, size=n_orders), unit="D"
    )
    quantities = rng.integers(1, 6, size=n_orders)
    unit_prices = np.round(base_prices * rng.uniform(0.82, 1.25, size=n_orders), 2)
    statuses = rng.choice(
        ["Completed", "Returned", "Cancelled", "Pending"],
        size=n_orders,
        p=[0.81, 0.08, 0.07, 0.04],
    )

    orders_df = pd.DataFrame({
        "order_id": [f"ORD-{i:06d}" for i in range(1, n_orders + 1)],
        "customer_id": order_cust_ids,
        "order_date": order_dates.strftime("%Y-%m-%d"),
        "category": order_categories,
        "quantity": quantities,
        "unit_price": unit_prices,
        "order_status": statuses,
    })
    orders_df["gross_amount"] = np.round(orders_df["quantity"] * orders_df["unit_price"], 2)

    # Inject order quality issues:
    # - Uniqueness: 45 duplicate order rows
    dup_order_rows = orders_df.sample(n=45, random_state=seed + 1)
    orders_df = pd.concat([orders_df, dup_order_rows], ignore_index=True)

    # - Completeness: missing unit_price
    na_price_idx = rng.choice(len(orders_df), size=30, replace=False)
    orders_df.loc[na_price_idx, "unit_price"] = np.nan

    # - Validity: negative quantity and extreme price outlier
    neg_qty_idx = rng.choice(len(orders_df), size=18, replace=False)
    orders_df.loc[neg_qty_idx, "quantity"] = -1 * orders_df.loc[neg_qty_idx, "quantity"].abs()

    outlier_idx = rng.choice(len(orders_df), size=8, replace=False)
    orders_df.loc[outlier_idx, "unit_price"] = orders_df.loc[outlier_idx, "unit_price"] * 25

    # - Consistency: mixed status casing & whitespace
    status_dirty_idx = rng.choice(len(orders_df), size=50, replace=False)
    orders_df.loc[status_dirty_idx, "order_status"] = " completed "

    # - Timeliness: a few future-dated rows beyond Dec 2026
    future_idx = rng.choice(len(orders_df), size=10, replace=False)
    orders_df.loc[future_idx, "order_date"] = "2027-06-15"

    return customers_df, orders_df


def main():
    output_dir = Path(__file__).resolve().parent / "raw"
    output_dir.mkdir(parents=True, exist_ok=True)
    customers_df, orders_df = generate_retail_tables()
    customers_df.to_csv(output_dir / "customers.csv", index=False)
    orders_df.to_csv(output_dir / "orders.csv", index=False)
    print(f"Generated {len(customers_df)} customer rows and {len(orders_df)} order rows in {output_dir}")


if __name__ == "__main__":
    main()
