"""
In model_logistic_regression.py the whole pipeline (TF-IDF + Logistic 
Regression) was saved. So don’t need to preprocess text manually when reusing.

This ensures consistent vectorization between training and inference.

The saved model (.pkl) can be reused in Streamlit, Flask, Django, or even in a
Jupyter Notebook.
"""
import joblib

# Load the model
model = joblib.load("sentiment_model.pkl")

# Example prediction
new_comments = [
    "The new policy will improve transparency.",
    "This amendment will increase compliance burden."
]

predictions = model.predict(new_comments)
print(predictions)
