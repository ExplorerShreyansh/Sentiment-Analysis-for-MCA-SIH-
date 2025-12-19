import joblib
import pandas as pd
from sklearn.model_selection import train_test_split
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.linear_model import LogisticRegression
from sklearn.metrics import classification_report, confusion_matrix
from sklearn.pipeline import Pipeline

# Load dataset
df = pd.read_csv("mock_sentiment_comments_500.csv")

# Split data into train/test
X_train, X_test, y_train, y_test = train_test_split(
    df['comment_text'], df['sentiment'],
    test_size=0.2, random_state=42, stratify=df['sentiment']
)

# Convert text to TF-IDF features
#vectorizer = TfidfVectorizer(max_features=5000, ngram_range=(1, 2))
#X_train_vec = vectorizer.fit_transform(X_train)
#X_test_vec = vectorizer.transform(X_test)

# Train Logistic Regression model
#clf = LogisticRegression(max_iter=300)
#clf.fit(X_train_vec, y_train)

# Make predictions
#y_pred = clf.predict(X_test_vec)

#Build pipeline (Vectorizer + Logistic Regression)
pipeline = Pipeline([
    ("tfidf", TfidfVectorizer(stop_words="english")),
    ("clf", LogisticRegression(max_iter=1000))
])
# Train model
pipeline.fit(X_train, y_train)

y_pred = pipeline.predict(X_test)
print(y_pred)
# Evaluate
print("Classification Report:")
print(classification_report(y_test, y_pred))

print("Confusion Matrix:")
print(confusion_matrix(y_test, y_pred))
# Save model and vectorizer
joblib.dump(pipeline, "sentiment_model.pkl")
print("✅ Model saved as sentiment_model.pkl")
