import pandas as pd
import joblib
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.linear_model import SGDClassifier
from sklearn.pipeline import Pipeline
from sklearn.metrics import accuracy_score, precision_score, recall_score, confusion_matrix

# ---------------------------
# Step 1: Define all possible classes upfront
# ---------------------------
ALL_CLASSES = ["positive", "negative", "neutral"]

# ---------------------------
# Step 2: Build pipeline
# ---------------------------
pipeline = Pipeline([
    ("tfidf", TfidfVectorizer(stop_words="english", max_features=5000)),
    ("clf", SGDClassifier(loss="log_loss", max_iter=1000, tol=1e-3))
])

# ---------------------------
# Step 3: Initial training (baseline)
# ---------------------------
df = pd.read_csv("mock_sentiment_comments_500.csv")

X_train = df["comment_text"].astype(str)
y_train = df["sentiment"].astype(str).str.lower().str.strip()

# First fit - must include ALL_CLASSES
X_train_tfidf = pipeline.named_steps["tfidf"].fit_transform(X_train)
pipeline.named_steps["clf"].partial_fit(X_train_tfidf, y_train, classes=ALL_CLASSES)

# ---------------------------
# Step 4: Evaluate
# ---------------------------
y_pred = pipeline.predict(X_train)
print("Accuracy:", accuracy_score(y_train, y_pred))
print("Precision:", precision_score(y_train, y_pred, average="weighted", zero_division=0))
print("Recall:", recall_score(y_train, y_pred, average="weighted", zero_division=0))
print("Confusion Matrix:\n", confusion_matrix(y_train, y_pred))

# ---------------------------
# Step 5: Incremental update with new incoming comments
# ---------------------------
new_comments = ["I love this product!", "Worst experience ever", "It is okay, not too good, not too bad"]
new_labels = ["positive", "negative", "neutral"]

X_new = pipeline.named_steps["tfidf"].transform(new_comments)
y_new = pd.Series(new_labels).astype(str).str.lower().str.strip()

pipeline.named_steps["clf"].partial_fit(X_new, y_new)

# ---------------------------
# Step 6: Save the updated pipeline
# ---------------------------
joblib.dump(pipeline, "sentiment_pipeline.pkl")
print("✅ Model saved as sentiment_pipeline.pkl")

# ---------------------------
# Step 7: Load the pipeline later and reuse it
# ---------------------------
loaded_pipeline = joblib.load("sentiment_pipeline.pkl")

# Test reuse
test_comment = ["The service was fantastic!"]
print("Prediction after reload:", loaded_pipeline.predict(test_comment)[0])
test_comment = ["I strongly support this new rule, it will bring transparency."]
print("Prediction after reload:", loaded_pipeline.predict(test_comment)[0])