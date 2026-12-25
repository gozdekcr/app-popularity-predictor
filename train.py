import pandas as pd
from sklearn.model_selection import train_test_split
from sklearn.tree import DecisionTreeClassifier

df = pd.read_csv("data/apps.csv")

# What the model can look at. I start with my own guess: only the category.
features = ["Category"]
X = pd.get_dummies(df[features])
y = df["Popular"]

# 80% to learn from, 20% kept secret for the exam
X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=0.2, random_state=42, stratify=y
)

# The simplest guess: say "not popular" for every app
baseline = (~y_test).mean()
print(f"Always 'not popular': {baseline:.1%} correct")

# First model: a decision tree that asks yes/no questions
model = DecisionTreeClassifier(random_state=42)
model.fit(X_train, y_train)
print(f"Decision tree:        {model.score(X_test, y_test):.1%} correct")