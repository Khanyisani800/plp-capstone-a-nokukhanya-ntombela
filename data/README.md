# Dataset Documentation & Privacy Statement (Phase 2: Prepare)

## 1. Source, Licence & Access
* **Dataset Name:** Track A Retail & E-Commerce Generator (`data/generate_retail_data.py`)
* **Source & Reproducibility:** Self-contained Python generator script in this repository (`data/generate_retail_data.py`) creating `customers.csv` and `orders.csv` (`data/raw/`) with deterministic seed `42` (6,200+ order rows across 2025–2026).
* **Licence:** Educational / Capstone Synthetic Dataset (MIT / PLP Capstone Use)
* **Date Accessed / Generated:** 2026-12-08

## 2. Table Grain & Fields Used
* **`customers.csv`:**
  * **Grain:** One row represents one customer account record (with intentional duplicate rows prior to cleaning).
  * **Fields Used:** `customer_id`, `region`, `acquisition_channel`, `signup_date`.
* **`orders.csv`:**
  * **Grain:** One row represents one order line item (with intentional duplicate rows prior to cleaning).
  * **Fields Used:** `order_id`, `customer_id`, `order_date`, `category`, `quantity`, `unit_price`, `order_status`, `gross_amount`.

## 3. Ethics & Privacy Statement (Section 3.23)
* **Personal or Sensitive Fields:** The generated dataset contains synthetic identifiers (`customer_id`) and broad location/channel attributes (`region`, `acquisition_channel`); no real names, emails, addresses, phone numbers, ID numbers, or payment card details exist.
* **What Was Removed or Pseudonymised:** Customer keys use non-identifying synthetic codes (`CUST-0001`, etc.) rather than real personal identifiers, and no sensitive personal data is collected or stored.
* **How Published Outputs Avoid Identifying Individuals:** All SQL results, charts, dashboard views, Excel tables, and executive summary figures report aggregated totals, averages, segment counts, and RFM tiers across customer groups rather than individual rows.
