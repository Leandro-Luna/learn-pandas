"""
Exercise 3.12: Dimensional Modeling - Query the Star Schema
==============================================================
Now use your star schema to answer business questions by joining
fact_sales with dimension tables.

1. Read the fact and dimension tables you built:
   - student_output/module_03/ex11_fact_sales.csv
   - student_output/module_03/ex10_dim_customer.csv
   - student_output/module_03/ex10_dim_product.csv
   - student_output/module_03/ex10_dim_date.csv

2. Answer this question:
   "What is the total revenue per country per quarter?"

   Join fact_sales -> dim_customer (for country) -> dim_date (for quarter)
   Group by country, quarter
   Sum line_total as total_revenue
   Round total_revenue to 2 decimal places
   Sort by country ascending, then quarter ascending

3. Save with columns: country, quarter, total_revenue

Save to student_output/module_03/ex12_star_query.csv
"""

import pandas as pd
from pathlib import Path


def solve() -> None:
    output_dir = Path("student_output/module_03")

    # TODO: Read fact and dimension tables
    # fact = pd.read_csv(output_dir / "ex11_fact_sales.csv")
    # dim_customer = pd.read_csv(output_dir / "ex10_dim_customer.csv")
    # dim_date = pd.read_csv(output_dir / "ex10_dim_date.csv")

    # TODO: Join fact with dim_customer to get country
    # df = pd.merge(fact, dim_customer[["customer_key", "country"]],
    #               on="customer_key")

    # TODO: Join with dim_date to get quarter
    # df = pd.merge(df, dim_date[["date_key", "quarter"]],
    #               on="date_key")

    # TODO: Group by country and quarter, sum revenue
    # result = df.groupby(["country", "quarter"])["line_total"].sum().reset_index()
    # result.columns = ["country", "quarter", "total_revenue"]
    # result["total_revenue"] = result["total_revenue"].round(2)

    # TODO: Sort and save
    # result = result.sort_values(["country", "quarter"])
    # result.to_csv(output_dir / "ex12_star_query.csv", index=False)

    pass


if __name__ == "__main__":
    solve()
    result = pd.read_csv("student_output/module_03/ex12_star_query.csv")
    print(result.to_string(index=False))
