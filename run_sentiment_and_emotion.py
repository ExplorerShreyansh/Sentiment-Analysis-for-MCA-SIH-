import pandas as pd
from transformers import pipeline

def word_count(text):
  if not text:
    return 0
  words = text.split()
  return len(words)

# Load CSV
df = pd.read_csv("mock_mca21_comments.csv")

# Choose model (3-class sentiment: negative / neutral / positive)
model_name = "cardiffnlp/twitter-roberta-base-sentiment"

# Load pipeline (auto-downloads from Hugging Face Hub if not cached)
sentiment_pipe = pipeline("sentiment-analysis", model=model_name)
#emotion_Pipe = pipeline("text-classification", model="j-hartmann/emotion-english-distilroberta-base")
emotion_Pipe = pipeline("text-classification",
                        model="bhadresh-savani/distilbert-base-uncased-emotion")
summary_pipe = pipeline("summarization", model="facebook/bart-large-cnn")
# Run predictions
results = []
emotion_results = []
summaries = []
for text in df["comment_text"].astype(str):
    print(f"Analyzing comment....{text[:10]}...")
    out = sentiment_pipe(text[:512])[0]   # limit long comments
    results.append(out)
    emotion_out = emotion_Pipe(text[:512])[0]
    emotion_results.append(emotion_out)
    try:
        wordcount = word_count(text)
        summary = summary_pipe(
          text[:1000],  # truncate to avoid long input issues
          max_length= 40,# if (wordcount>40) else wordcount,  # ~1–2 sentences
          min_length=10,
          do_sample=False
        )[0]["summary_text"]
    except Exception as e:
        print ("Error generating summary:", e)
        summary = "Summary not available"
    summaries.append(summary)
    print(summary)
df["sentiment_label"] = [r["label"] for r in results]
df["sentiment_score"] = [r["score"] for r in results]
df["emotion_label"] = [r["label"] for r in emotion_results]
df["emotion_score"] = [r["score"] for r in emotion_results]
df["summary"] = summaries

# Optional: map labels (for this model)
label_mapping = {
    "LABEL_0": "negative",
    "LABEL_1": "neutral",
    "LABEL_2": "positive"
}
df["sentiment_label"] = df["sentiment_label"].map(label_mapping)



# Save results
df.to_csv("mock_mca21_comments_with_sentiment.csv", index=False)
print("Analysis complete! Results saved to mock_mca21_comments_with_sentiment.csv")
