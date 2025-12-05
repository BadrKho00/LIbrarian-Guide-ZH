import pandas as pd

# 1) Load raw files
items = pd.read_csv("data/raw/items.csv")              # has: Title, Author, Subjects, i
inter = pd.read_csv("data/raw/interactions_train.csv") # has: u, i, t

# 2) Compute popularity = number of interactions per item i
popularity = inter.groupby("i").size().reset_index(name="popularity")

# 3) Merge popularity into items on column 'i'
items_clean = items.merge(popularity, on="i", how="left")

# 4) Rename columns to standard names for the app
items_clean = items_clean.rename(columns={
    "i": "book_id",
    "Title": "title",
    "Author": "author",
    "Subjects": "subjects"
})

# 5) Fill missing popularity with 0
items_clean["popularity"] = items_clean["popularity"].fillna(0)

# 6) Keep only the columns we need
items_clean = items_clean[["book_id", "title", "author", "subjects", "popularity"]]

# 7) Save to data/items_clean.csv
items_clean.to_csv("data/items_clean.csv", index=False)

print("items_clean.csv CREATED with", len(items_clean), "rows")
