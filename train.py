import pandas as pd
from sklearn.model_selection import train_test_split

df = pd.read_csv("data/apps.csv")

# 80% to learn from, 20% kept secret for the exam
train, test = train_test_split(
    df, test_size=0.2, random_state=42, stratify=df["Popular"]
)
print("Train:", len(train), "apps,", f"{train['Popular'].mean():.0%} popular")
print("Test: ", len(test), "apps,", f"{test['Popular'].mean():.0%} popular")