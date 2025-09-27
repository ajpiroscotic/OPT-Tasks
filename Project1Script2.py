# Script two with Pandas

import pandas as pd

df = pd.read_csv("ads.csv")

# Overall stats
print(df.describe(include="all"))

# Unique values and frequencies for categoricals
for col in df.select_dtypes(include="object").columns:
    print(f"\nColumn: {col}")
    print("Unique count:", df[col].nunique())
    print("Most frequent:\n", df[col].value_counts().head(5))

agg_page = df.groupby("page_id").agg(["count", "mean", "min", "max"])
print("\nAggregated by page_id:\n", agg_page)

# Aggregation by (page_id, ad_id)
agg_page_ad = df.groupby(["page_id", "ad_id"]).agg(["count", "mean", "min", "max"])
print("\nAggregated by (page_id, ad_id):\n", agg_page_ad)
