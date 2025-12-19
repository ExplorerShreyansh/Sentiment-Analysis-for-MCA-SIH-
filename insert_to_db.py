import pandas as pd
import mysql.connector

# Load analyzed results (CSV generated earlier)
df = pd.read_csv("mock_mca21_comments_with_sentiment.csv")

# Connect to database
conn = mysql.connector.connect(
    host="localhost",
    user="root",
    password="Mysqlp@ssw0rd",
    database="mca_sentiment_analysis"
)
cursor = conn.cursor()

# Insert or Update
for _, row in df.iterrows():
    sql = """
    INSERT INTO comments (comment_date, comment_id, comment_text, summary, sentiment_label, sentiment_score, emotion_label, emotion_score)
    VALUES (%s, %s, %s, %s, %s, %s, %s, %s)
    ON DUPLICATE KEY UPDATE
        sentiment_label = VALUES(sentiment_label),
        sentiment_score = VALUES(sentiment_score),
        emotion_label   = VALUES(emotion_label),
        emotion_score   = VALUES(emotion_score),
        analysis_timestamp = CURRENT_TIMESTAMP
    """
    cursor.execute(sql, (
        row["date"],
        row["comment_id"],
        row["comment_text"],
        row["summary"],
        row["sentiment_label"],
        float(row["sentiment_score"]),
        row["emotion_label"],
        float(row["emotion_score"])
    ))

# Commit changes
conn.commit()
cursor.close()
conn.close()

print("Database updated successfully!")
