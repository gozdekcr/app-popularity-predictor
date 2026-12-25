import pandas as pd

# The cleaned data from my google-play-data-cleaning project
df = pd.read_csv("data/googleplaystore_clean.csv")

# The answer we want to guess: does the app have at least 1 million installs?
df["Popular"] = df["Installs"] >= 1_000_000

# Only the things I know before release, plus the answer
columns = ["App", "Category", "Size_MB", "Price", "Content Rating", "Popular"]
df = df[columns]
df.to_csv("data/apps.csv", index=False)

print("Apps:", len(df))
print("Popular apps:", df["Popular"].sum(), f"({df['Popular'].mean():.0%})")

share = df.groupby("Category")["Popular"].agg(["mean", "size"]).sort_values("mean")
print("\nLowest share of popular apps:")
print(share.head(5))
print("\nHighest share of popular apps:")
print(share.tail(5))