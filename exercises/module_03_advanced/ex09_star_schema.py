"""
Exercise 3.9: Dimensional Modeling - Design Star Schema
=========================================================
BACKGROUND:
In data warehousing, a "star schema" separates data into:
- FACT tables: contain measurable events (sales transactions)
  with foreign keys to dimension tables and numeric measures
- DIMENSION tables: contain descriptive attributes (who, what, when, where)

Your task: Given our transactional data (sales, customers, products),
design a star schema by returning a dictionary describing the tables.

1. Define a fact table 'fact_sales' with:
   - Surrogate key: sale_key (auto-increment, not from source)
   - Foreign keys: customer_key, product_key, date_key
   - Measures: quantity, unit_price, line_total
   - Degenerate dimension: order_id (kept in fact for traceability)

2. Define dimension tables:
   - dim_customer: customer_key, customer_id, name, email, country
   - dim_product: product_key, product_id, name, category, price
   - dim_date: date_key, full_date, year, month, day, day_of_week, quarter, is_weekend

3. Return a dict with table names as keys and column lists as values

This exercise is pytest validated.
"""


def solve() -> dict[str, list[str]]:
    # TODO: Define the star schema as a dictionary
    # schema = {
    #     "fact_sales": [
    #         "sale_key", "order_id", "customer_key", "product_key",
    #         "date_key", "quantity", "unit_price", "line_total"
    #     ],
    #     "dim_customer": [
    #         "customer_key", "customer_id", "name", "email", "country"
    #     ],
    #     "dim_product": [
    #         "product_key", "product_id", "name", "category", "price"
    #     ],
    #     "dim_date": [
    #         "date_key", "full_date", "year", "month", "day",
    #         "day_of_week", "quarter", "is_weekend"
    #     ],
    # }

    # TODO: Return the schema
    return {}  # Replace this


if __name__ == "__main__":
    schema = solve()
    for table, columns in schema.items():
        print(f"\n{table}:")
        for col in columns:
            print(f"  - {col}")
