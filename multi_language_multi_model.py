import pandas as pd
from langdetect import detect
from transformers import pipeline

# 1️⃣ Load Models
# Multilingual model for Indic languages (incl. Odia, Hindi, etc.)
indic_sentiment = pipeline("text-classification", 
                            model="ai4bharat/IndicBERTv2-alpha-SentimentClassification")

indic_emotion = pipeline("text-classification", 
                         model="bhadresh-savani/distilbert-base-uncased-emotion")  # fallback multilingual emotion model

# English-specific sentiment model (more accurate for English)
eng_sentiment = pipeline("sentiment-analysis", 
                         model="cardiffnlp/twitter-roberta-base-sentiment")

eng_emotion = pipeline("text-classification", 
                       model="j-hartmann/emotion-english-distilroberta-base")

# 2️⃣ Language-aware Analyzer
def analyze_text(text):
    try:
        lang = detect(text)
    except:
        lang = "unknown"

    result = {}

    if lang in ["or", "hi", "bn", "ta", "te", "ml", "kn", "gu", "mr", "pa"]:  # supported Indian langs
        sentiment = indic_sentiment(text[:512])[0]
        emotion = indic_emotion(text[:512])[0]  # can replace with Indic emotion model if available
    elif lang == "en":
        sentiment = eng_sentiment(text[:512])[0]
        emotion = eng_emotion(text[:512])[0]
    else:
        # fallback: use multilingual sentiment + emotion
        sentiment = indic_sentiment(text[:512])[0]
        emotion = indic_emotion(text[:512])[0]

    result["language"] = lang
    result["sentiment_label"] = sentiment["label"]
    result["sentiment_score"] = round(sentiment["score"], 3)
    result["emotion_label"] = emotion["label"]
    result["emotion_score"] = round(emotion["score"], 3)

    return result

# 3️⃣ Example usage
comments = [
    "The proposed change in Rule 7 will improve compliance efficiency.",  # English
    "ନୂତନ ନିୟମଟି ଭଲ, କିନ୍ତୁ ସାଧାରଣ ଲୋକଙ୍କ ପାଇଁ କିଛି କଷ୍ଟକର।",  # Odia
    "यह संशोधन बहुत सहायक है।",  # Hindi
]

results = [analyze_text(c) for c in comments]

df = pd.DataFrame(results)
print(df)
