# Option B: online incremental training with HashingVectorizer
import joblib
from sklearn.feature_extraction.text import HashingVectorizer
from sklearn.linear_model import SGDClassifier
import numpy as np

MODEL_PATH = "sentiment_pipeline.pkl"
ALL_CLASSES = ["positive", "negative", "neutral"]

# 1) Create or load model
try:
    saved = joblib.load(MODEL_PATH)
    hv = saved["vectorizer"]
    clf = saved["clf"]
    classes = saved["classes"]
    print("Loaded existing online model")
except FileNotFoundError:
    # initialize fresh
    n_features = 2**18   # choose power of two (e.g., 2**16..2**20)
    hv = HashingVectorizer(n_features=n_features, alternate_sign=False, norm='l2')
    clf = SGDClassifier(loss="log_loss", random_state=42)
    # Note: you *must* call partial_fit with classes on the very first call
    classes = ALL_CLASSES
    # Optionally, seed with a small initial batch if you have one

# 2) Example initial batch (if model brand new you must do this once)
"""initial_texts = ["The policy is excellent", "This imposes burden"]
initial_labels = ["positive", "negative"]
X_init = hv.transform(initial_texts)
clf.partial_fit(X_init, initial_labels, classes=classes)"""

# 3) Incremental update with new comments
new_comments = ["I support the changes", "This is too strict"]
new_labels = ["positive", "negative"]
X_new = hv.transform(new_comments)
clf.partial_fit(X_new, new_labels)  # don't need classes after first call

# 4) Save model
joblib.dump({"vectorizer": hv, "clf": clf, "classes": classes}, MODEL_PATH)
print("Saved online model to", MODEL_PATH)
