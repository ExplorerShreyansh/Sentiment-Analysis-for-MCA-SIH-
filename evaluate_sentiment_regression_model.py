"""
What You’ll Get:
Accuracy – overall correct predictions.
Precision, Recall, F1 – balances performance across multiple classes (important for MCA comments).
Classification Report – per-class metrics (e.g., Positive, Negative, Neutral).
Confusion Matrix Heatmap – shows where the model is making mistakes.
"""
import pandas as pd
from sklearn.model_selection import train_test_split
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.linear_model import LogisticRegression
from sklearn.pipeline import Pipeline
from sklearn.metrics import accuracy_score, precision_score, recall_score, f1_score, confusion_matrix, classification_report
import seaborn as sns
import matplotlib.pyplot as plt

# 1. Load dataset
df = pd.read_csv("mock_sentiment_comments_500.csv")
X = df["comment_text"]
y = df["sentiment"]

# 2. Train-test split
X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=0.2, random_state=42, stratify=y
)

# 3. Build pipeline
pipeline = Pipeline([
    ("tfidf", TfidfVectorizer(stop_words="english")),
    ("clf", LogisticRegression(max_iter=1000))
])

# 4. Train model
pipeline.fit(X_train, y_train)

# 5. Predictions
y_pred = pipeline.predict(X_test)

# 6. Evaluation Metrics
print("✅ Accuracy:", accuracy_score(y_test, y_pred))
print("✅ Precision (weighted):", precision_score(y_test, y_pred, average="weighted"))
print("✅ Recall (weighted):", recall_score(y_test, y_pred, average="weighted"))
print("✅ F1 Score (weighted):", f1_score(y_test, y_pred, average="weighted"))

print("\n🔍 Classification Report:\n")
print(classification_report(y_test, y_pred))

# 7. Confusion Matrix
cm = confusion_matrix(y_test, y_pred, labels=pipeline.classes_)
plt.figure(figsize=(6,5))
sns.heatmap(cm, annot=True, fmt="d", cmap="Blues", xticklabels=pipeline.classes_, yticklabels=pipeline.classes_)
plt.xlabel("Predicted")
plt.ylabel("Actual")
plt.title("Confusion Matrix - Logistic Regression Sentiment Model")
plt.show()
