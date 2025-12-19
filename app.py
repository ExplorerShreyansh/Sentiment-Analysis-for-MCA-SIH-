import streamlit as st
import pandas as pd
from transformers import pipeline
from wordcloud import WordCloud, STOPWORDS
import matplotlib.pyplot as plt

# Load sentiment model
@st.cache_resource
def load_sentiment_model():
    model_name = "cardiffnlp/twitter-roberta-base-sentiment"
    return pipeline("sentiment-analysis", model=model_name)

# NEW: Load summarization model
@st.cache_resource
def load_summary_model():
    return pipeline("summarization", model="facebook/bart-large-cnn")

sentiment_pipe = load_sentiment_model()
summary_pipe = load_summary_model()  # NEW

# App UI
st.set_page_config(page_title="eConsult Sentiment Analysis", layout="wide")
st.title("📊 Sentiment + Summary Analysis of e-Consultation Comments")

uploaded_file = st.file_uploader("Upload a CSV file with comments", type=["csv"])

if uploaded_file:
    df = pd.read_csv(uploaded_file)
    st.subheader("📂 Preview of Uploaded Data")
    st.dataframe(df.head())

    if st.button("Run Full Analysis"):
        # Sentiment analysis
        results = []
        for text in df["comment_text"].astype(str):
            out = sentiment_pipe(text[:512])[0]   # truncate long comments
            results.append(out)

        df["sentiment_label"] = [r["label"] for r in results]
        df["sentiment_score"] = [r["score"] for r in results]

        # Map labels
        label_mapping = {
            "LABEL_0": "negative",
            "LABEL_1": "neutral",
            "LABEL_2": "positive"
        }
        df["sentiment_label"] = df["sentiment_label"].map(label_mapping)

        # NEW: Summarization
        summaries = []
        for text in df["comment_text"].astype(str):
            try:
                summary = summary_pipe(
                    text[:1000],  # truncate to avoid long input issues
                    max_length=40,  # ~1–2 sentences
                    min_length=10,
                    do_sample=False
                )[0]["summary_text"]
            except Exception:
                summary = "Summary not available"
            summaries.append(summary)

        df["summary"] = summaries  # NEW

        st.success("✅ Analysis complete!")
        st.subheader("📑 Results with Summaries")
        st.dataframe(df[["comment_text", "summary", "sentiment_label", "sentiment_score"]].head(20))

        # Sentiment distribution
        st.subheader("📊 Sentiment Distribution")
        counts = df["sentiment_label"].value_counts()
        st.bar_chart(counts)

        # Word Cloud
        st.subheader("☁ Word Cloud of Comments")
        text = " ".join(df["comment_text"].astype(str).tolist())
        wc = WordCloud(width=1200, height=600, stopwords=set(STOPWORDS)).generate(text)

        fig, ax = plt.subplots(figsize=(10,5))
        ax.imshow(wc, interpolation="bilinear")
        ax.axis("off")
        st.pyplot(fig)

        # Download button
        csv = df.to_csv(index=False).encode("utf-8")
        st.download_button("⬇ Download Results CSV", csv, "sentiment_summary_results.csv", "text/csv")
else:
    st.info("👆 Upload a CSV with a column named `comment_text` to start.")
