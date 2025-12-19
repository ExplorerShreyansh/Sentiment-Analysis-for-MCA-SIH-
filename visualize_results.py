import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
from wordcloud import WordCloud, STOPWORDS

df = pd.read_csv("mock_mca21_comments_with_sentiment.csv")

# Sentiment distribution
counts = df["sentiment_label"].value_counts()
counts.plot(kind="pie", title="Sentiment Distribution")
plt.savefig("sentiment_pie.png")
plt.close()

# Sentiment distribution
counts = df["emotion_label"].value_counts()
counts.plot(kind="pie", title="Emotion Distribution")
plt.savefig("emotion_pie.png")
plt.close()


# Generate circular mask
x, y = np.ogrid[:600, :600]  # height x width of mask
center_x, center_y = 300, 300
radius = 280
# Create circular mask (white=word area, black=background)
circular_mask = ((x - center_x) ** 2 + (y - center_y) ** 2 > radius ** 2) * 255
circular_mask = circular_mask.astype(np.uint8)

# Word cloud
text = " ".join(df["comment_text"].astype(str).tolist())

#wc = WordCloud(width=1200, height=600, stopwords=set(STOPWORDS)).generate(text)
# Generate word cloud with circular mask
wc = WordCloud(width=600, height=600,
               mask=circular_mask,
               background_color="black",
               stopwords=set(STOPWORDS),
               contour_color="steelblue",
               contour_width=2).generate(text)
plt.figure(figsize=(8, 8))
plt.imshow(wc, interpolation="bilinear")
plt.axis("off")
plt.savefig("wordcloud.png")
plt.close()

print("Saved sentiment_bar.png and wordcloud.png")
