from __future__ import annotations

from typing import Any
import numpy as np
import pandas as pd


def _log_step(
    cleaning_log: list[dict[str, Any]],
    table: str,
    step: str,
    rows_before: int,
    rows_after: int,
    details: str,
) -> None:
    cleaning_log.append(
        {
            "table": table,
            "step": step,
            "rows_before": rows_before,
            "rows_after": rows_after,
            "rows_delta": rows_after - rows_before,
            "details": details,
        }
    )


def _clean_text_columns(df: pd.DataFrame, cols: list[str]) -> pd.DataFrame:
    df = df.copy()
    for col in cols:
        if col in df.columns:
            df[col] = (
                df[col]
                .astype("string")
                .str.strip()
                .replace({"": pd.NA, "nan": pd.NA, "None": pd.NA, "NULL": pd.NA, "null": pd.NA})
            )
    return df


def clean_retail_tables(
    customers_raw: pd.DataFrame,
    orders_raw: pd.DataFrame,
    reference_date: str = "2026-12-08",
) -> tuple[pd.DataFrame, pd.DataFrame, list[dict[str, Any]]]:
    cleaning_log: list[dict[str, Any]] = []
    cutoff = pd.Timestamp(reference_date)

    # --- CUSTOMERS CLEANING ---
    customers = customers_raw.copy()
    before = len(customers)
    customers = _clean_text_columns(customers, ["customer_id", "name", "email", "region", "segment"])
    if "customer_id" in customers.columns:
        customers["customer_id"] = customers["customer_id"].str.upper()
    if "region" in customers.columns:
        customers["region"] = customers["region"].str.title().fillna("Unknown")
    _log_step(
        cleaning_log,
        "customers",
        "standardize_text_and_region",
        before,
        len(customers),
        "Stripped whitespace, normalised IDs/regions, and filled missing region with 'Unknown'.",
    )

    before = len(customers)
    customers = customers.drop_duplicates().reset_index(drop=True)
    _log_step(
        cleaning_log,
        "customers",
        "drop_exact_duplicates",
        before,
        len(customers),
        "Removed exact duplicate customer rows.",
    )

    if "customer_id" in customers.columns:
        before = len(customers)
        customers = customers.drop_duplicates(subset=["customer_id"], keep="first").reset_index(drop=True)
        _log_step(
            cleaning_log,
            "customers",
            "drop_duplicate_customer_id",
            before,
            len(customers),
            "Enforced unique customer_id keeping first occurrence.",
        )

    # --- ORDERS CLEANING ---
    orders = orders_raw.copy()
    before = len(orders)
    orders = _clean_text_columns(orders, ["order_id", "customer_id", "category", "product_name", "order_status"])
    if "order_id" in orders.columns:
        orders["order_id"] = orders["order_id"].str.upper()
    if "customer_id" in orders.columns:
        orders["customer_id"] = orders["customer_id"].str.upper()
    if "category" in orders.columns:
        orders["category"] = orders["category"].str.title().fillna("Other")
    if "order_status" in orders.columns:
        orders["order_status"] = orders["order_status"].str.lower().fillna("completed")
    _log_step(
        cleaning_log,
        "orders",
        "standardize_text_fields",
        before,
        len(orders),
        "Stripped whitespace and normalised order_id, customer_id, category, and order_status.",
    )

    # Deduplicate AFTER text standardisation so near-identical rows are caught
    before = len(orders)
    orders = orders.drop_duplicates().reset_index(drop=True)
    _log_step(
        cleaning_log,
        "orders",
        "drop_exact_duplicates",
        before,
        len(orders),
        "Removed exact duplicate order rows after text standardisation.",
    )

    if "order_id" in orders.columns:
        before = len(orders)
        orders = orders.drop_duplicates(subset=["order_id"], keep="first").reset_index(drop=True)
        _log_step(
            cleaning_log,
            "orders",
            "drop_duplicate_order_id",
            before,
            len(orders),
            "Removed any remaining duplicate order_id rows keeping first occurrence.",
        )

    # Parse dates and remove invalid or post-cutoff future dates
    if "order_date" in orders.columns:
        before = len(orders)
        parsed_dates = pd.to_datetime(orders["order_date"], errors="coerce")
        valid_mask = parsed_dates.notna() & (parsed_dates <= cutoff)
        orders = orders.loc[valid_mask].copy()
        orders["order_date"] = parsed_dates.loc[valid_mask].dt.strftime("%Y-%m-%d")
        orders = orders.reset_index(drop=True)
        _log_step(
            cleaning_log,
            "orders",
            "filter_valid_dates",
            before,
            len(orders),
            f"Removed unparseable order_date rows or dates after {reference_date}.",
        )

    # Numeric types & validity checks
    if "quantity" in orders.columns:
        before = len(orders)
        orders["quantity"] = pd.to_numeric(orders["quantity"], errors="coerce")
        orders = orders.loc[orders["quantity"].notna() & (orders["quantity"] > 0)].copy()
        orders["quantity"] = orders["quantity"].astype(int).reset_index(drop=True)
        _log_step(
            cleaning_log,
            "orders",
            "filter_positive_quantity",
            before,
            len(orders),
            "Removed rows with missing, non-numeric, or non-positive quantity.",
        )

    if "unit_price" in orders.columns:
        orders["unit_price"] = pd.to_numeric(orders["unit_price"], errors="coerce")
        missing_prices = int(orders["unit_price"].isna().sum())
        category_medians = orders.groupby("category")["unit_price"].transform("median")
        global_median = float(orders["unit_price"].median())
        orders["unit_price"] = (
            orders["unit_price"]
            .fillna(category_medians)
            .fillna(global_median)
            .clip(lower=0.01)
        )
        _log_step(
            cleaning_log,
            "orders",
            "impute_missing_unit_price",
            len(orders),
            len(orders),
            f"Imputed {missing_prices} missing unit_price values using category median (fallback global median).",
        )

        # Cap extreme upper outliers at 99th percentile
        cap_99 = float(np.nanpercentile(orders["unit_price"], 99))
        capped_count = int((orders["unit_price"] > cap_99).sum())
        orders["unit_price"] = np.where(orders["unit_price"] > cap_99, cap_99, orders["unit_price"]).round(2)
        _log_step(
            cleaning_log,
            "orders",
            "cap_unit_price_outliers",
            len(orders),
            len(orders),
            f"Capped {capped_count} unit_price values at 99th percentile ({cap_99:.2f}).",
        )

    # Recalculate gross_amount consistently
    if {"quantity", "unit_price"}.issubset(orders.columns):
        orders["gross_amount"] = (orders["quantity"] * orders["unit_price"]).round(2)
        _log_step(
            cleaning_log,
            "orders",
            "recalculate_gross_amount",
            len(orders),
            len(orders),
            "Recomputed gross_amount = ROUND(quantity * unit_price, 2).",
        )

    # Final uniqueness check on order_id
    dup_order_ids = int(orders["order_id"].duplicated().sum()) if "order_id" in orders.columns else 0
    _log_step(
        cleaning_log,
        "orders",
        "post_cleaning_uniqueness_audit",
        len(orders),
        len(orders),
        f"Post-cleaning duplicate order_id count: {dup_order_ids}.",
    )

    return customers, orders, cleaning_log
