from __future__ import annotations

from dataclasses import dataclass
from typing import Any

import numpy as np
import pandas as pd


@dataclass
class CleaningLog:
    entries: list[dict[str, Any]]

    def add(
        self,
        table: str,
        dimension: str,
        step: str,
        rows_before: int,
        rows_after: int,
        rows_affected: int,
        action: str,
    ) -> None:
        self.entries.append({
            "table": table,
            "dimension": dimension,
            "step": step,
            "rows_before": rows_before,
            "rows_after": rows_after,
            "rows_affected": rows_affected,
            "action": action,
        })

    def to_dataframe(self) -> pd.DataFrame:
        return pd.DataFrame(self.entries)


def audit_data_quality(
    customers_df: pd.DataFrame,
    orders_df: pd.DataFrame,
    reference_date: str = "2026-12-08",
) -> pd.DataFrame:
    """Run a six-dimension audit across customers and orders tables."""
    ref_dt = pd.to_datetime(reference_date)
    orders_dt = pd.to_datetime(orders_df["order_date"], errors="coerce")
    signup_dt = pd.to_datetime(customers_df["signup_date"], errors="coerce")

    audit_rows = [
        # 1. Uniqueness
        {
            "table": "customers",
            "dimension": "Uniqueness",
            "issue_count": int(customers_df.duplicated().sum()),
            "detail": "Exact duplicate customer rows",
        },
        {
            "table": "orders",
            "dimension": "Uniqueness",
            "issue_count": int(orders_df.duplicated().sum()),
            "detail": "Exact duplicate order line rows",
        },
        # 2. Completeness
        {
            "table": "customers",
            "dimension": "Completeness",
            "issue_count": int(customers_df["region"].isna().sum()),
            "detail": "Missing region values",
        },
        {
            "table": "orders",
            "dimension": "Completeness",
            "issue_count": int(orders_df["unit_price"].isna().sum()),
            "detail": "Missing unit_price values",
        },
        # 3. Validity
        {
            "table": "orders",
            "dimension": "Validity",
            "issue_count": int((orders_df["quantity"] <= 0).sum()),
            "detail": "Non-positive order quantities",
        },
        {
            "table": "orders",
            "dimension": "Validity",
            "issue_count": int((orders_df["unit_price"].fillna(0) > 10000).sum()),
            "detail": "Extreme unit_price outliers (> 10,000)",
        },
        # 4. Consistency
        {
            "table": "customers",
            "dimension": "Consistency",
            "issue_count": int(
                (customers_df["region"].dropna().astype(str) != customers_df["region"].dropna().astype(str).str.strip().str.title()).sum()
            ),
            "detail": "Inconsistent casing/whitespace in region",
        },
        {
            "table": "orders",
            "dimension": "Consistency",
            "issue_count": int(
                (orders_df["order_status"].dropna().astype(str) != orders_df["order_status"].dropna().astype(str).str.strip().str.title()).sum()
            ),
            "detail": "Inconsistent casing/whitespace in order_status",
        },
        # 5. Timeliness
        {
            "table": "orders",
            "dimension": "Timeliness",
            "issue_count": int((orders_dt > ref_dt).sum()),
            "detail": f"Order dates after reference date ({reference_date})",
        },
        {
            "table": "customers",
            "dimension": "Timeliness",
            "issue_count": int((signup_dt > ref_dt).sum()),
            "detail": f"Signup dates after reference date ({reference_date})",
        },
        # 6. Referential Integrity / Accuracy
        {
            "table": "orders",
            "dimension": "Accuracy / Integrity",
            "issue_count": int((~orders_df["customer_id"].isin(customers_df["customer_id"])).sum()),
            "detail": "Orders referencing unknown customer_id",
        },
    ]
    return pd.DataFrame(audit_rows)


def clean_retail_tables(
    customers_df: pd.DataFrame,
    orders_df: pd.DataFrame,
    reference_date: str = "2026-12-08",
) -> tuple[pd.DataFrame, pd.DataFrame, pd.DataFrame]:
    """Clean customers and orders tables deterministically and return (clean_customers, clean_orders, cleaning_log)."""
    log = CleaningLog(entries=[])
    ref_dt = pd.to_datetime(reference_date)

    # --- Clean customers ---
    cust = customers_df.copy()
    before_n = len(cust)
    cust = cust.drop_duplicates().reset_index(drop=True)
    log.add(
        table="customers",
        dimension="Uniqueness",
        step="drop_exact_duplicates",
        rows_before=before_n,
        rows_after=len(cust),
        rows_affected=before_n - len(cust),
        action="Removed exact duplicate customer rows",
    )

    before_n = len(cust)
    cust["region"] = cust["region"].astype("string").str.strip().str.title()
    affected_case = int((customers_df.drop_duplicates()["region"].dropna().astype(str) != customers_df.drop_duplicates()["region"].dropna().astype(str).str.strip().str.title()).sum())
    log.add(
        table="customers",
        dimension="Consistency",
        step="standardize_region",
        rows_before=before_n,
        rows_after=len(cust),
        rows_affected=affected_case,
        action="Standardised region text casing and whitespace",
    )

    missing_reg_mask = cust["region"].isna() | (cust["region"] == "") | (cust["region"] == "<Na>")
    missing_reg_count = int(missing_reg_mask.sum())
    cust.loc[missing_reg_mask, "region"] = "Unknown"
    log.add(
        table="customers",
        dimension="Completeness",
        step="impute_missing_region",
        rows_before=len(cust),
        rows_after=len(cust),
        rows_affected=missing_reg_count,
        action="Filled missing customer region with 'Unknown'",
    )

    cust["acquisition_channel"] = cust["acquisition_channel"].astype("string").str.strip().str.title()
    cust["signup_date"] = pd.to_datetime(cust["signup_date"], errors="coerce")

    # --- Clean orders ---
    ords = orders_df.copy()
    before_n = len(ords)
    ords = ords.drop_duplicates().reset_index(drop=True)
    log.add(
        table="orders",
        dimension="Uniqueness",
        step="drop_exact_duplicates",
        rows_before=before_n,
        rows_after=len(ords),
        rows_affected=before_n - len(ords),
        action="Removed exact duplicate order line rows",
    )

    ords["order_status"] = ords["order_status"].astype("string").str.strip().str.title()
    ords["category"] = ords["category"].astype("string").str.strip()
    ords["order_date"] = pd.to_datetime(ords["order_date"], errors="coerce")

    # Filter out future-dated or invalid-date rows
    before_n = len(ords)
    valid_date_mask = ords["order_date"].notna() & (ords["order_date"] <= ref_dt)
    ords = ords.loc[valid_date_mask].reset_index(drop=True)
    log.add(
        table="orders",
        dimension="Timeliness",
        step="filter_future_orders",
        rows_before=before_n,
        rows_after=len(ords),
        rows_affected=before_n - len(ords),
        action=f"Excluded orders dated after {reference_date}",
    )

    # Filter non-positive quantities
    before_n = len(ords)
    valid_qty_mask = ords["quantity"] > 0
    ords = ords.loc[valid_qty_mask].reset_index(drop=True)
    log.add(
        table="orders",
        dimension="Validity",
        step="filter_positive_quantity",
        rows_before=before_n,
        rows_after=len(ords),
        rows_affected=before_n - len(ords),
        action="Excluded rows with quantity <= 0",
    )

    # Impute missing unit_price using category median
    missing_price_count = int(ords["unit_price"].isna().sum())
    cat_medians = ords.groupby("category")["unit_price"].transform("median")
    ords["unit_price"] = ords["unit_price"].fillna(cat_medians)
    log.add(
        table="orders",
        dimension="Completeness",
        step="impute_missing_unit_price",
        rows_before=len(ords),
        rows_after=len(ords),
        rows_affected=missing_price_count,
        action="Imputed missing unit_price with category median",
    )

    # Cap extreme price outliers at 99th percentile per category
    before_n = len(ords)
    p99_by_cat = ords.groupby("category")["unit_price"].transform(lambda s: np.nanpercentile(s, 99))
    outlier_mask = ords["unit_price"] > p99_by_cat
    outlier_count = int(outlier_mask.sum())
    ords.loc[outlier_mask, "unit_price"] = np.round(p99_by_cat.loc[outlier_mask], 2)
    log.add(
        table="orders",
        dimension="Validity",
        step="cap_unit_price_outliers",
        rows_before=before_n,
        rows_after=len(ords),
        rows_affected=outlier_count,
        action="Capped unit_price above category 99th percentile",
    )

    # Recalculate gross_amount cleanly
    ords["gross_amount"] = np.round(ords["quantity"] * ords["unit_price"], 2)
    log.add(
        table="orders",
        dimension="Accuracy / Integrity",
        step="recalculate_gross_amount",
        rows_before=len(ords),
        rows_after=len(ords),
        rows_affected=len(ords),
        action="Recomputed gross_amount = quantity * unit_price",
    )

    return cust, ords, log.to_dataframe()
