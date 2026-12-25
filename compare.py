import pandas as pd
from sklearn.model_selection import train_test_split
from sklearn.tree import DecisionTreeClassifier

df = pd.read_csv("data/apps.csv")
y = df["Popular"]

# Give the model different information each time and compare the exam scores
experiments = [
    ["Category"],
    ["Size_MB"],
    ["Price"],
    ["Content Rating"],
    ["Category", "Size_MB", "Price", "Content Rating"],
]

for features in experiments:
    X = pd.get_dummies(df[features])
    X_train, X_test, y_train, y_test = train_test_split(
        X, y, test_size=0.2, random_state=42, stratify=y
    )
    model = DecisionTreeClassifier(random_state=42)
    model.fit(X_train, y_train)
    name = " + ".join(features)
    print(f"{model.score(X_test, y_test):.1%}  {name}")