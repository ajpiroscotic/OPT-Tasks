#Script Three with Polar


import polars as pl

df = pl.read_csv(""C:\Users\Anjaneya Padwal\Downloads\2024_fb_ads_president_scored_anon\2024_fb_ads_president_scored_anon.csv"")

# Overall stats
print(df.describe())


for col in df.columns:
    if df[col].dtype == pl.Utf8:
        print(f"\nColumn: {col}")
        print("Unique count:", df[col].n_unique())
        print("Most frequent:\n", df[col].value_counts().head(5))

# Aggregation by page_id
agg_page = df.groupby("page_id").agg([
    pl.col("*").count().alias("count"),
    pl.all().mean().suffix("_mean"),
    pl.all().min().suffix("_min"),
    pl.all().max().suffix("_max")
])
print(agg_page)

agg_page_ad = df.groupby(["page_id", "ad_id"]).agg([
    pl.col("*").count().alias("count"),
    pl.all().mean().suffix("_mean"),
    pl.all().min().suffix("_min"),
    pl.all().max().suffix("_max")
])
print(agg_page_ad)
