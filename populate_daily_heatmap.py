import mysql.connector
from datetime import date

# Connect to MySQL
conn = mysql.connector.connect(
    host="localhost",
    user="root",
    password="Mysqlp@ssw0rd",
    database="mca_sentiment_analysis"
)
cursor = conn.cursor()

# 1. Get latest date from comments table
cursor.execute("SELECT MAX(comment_date) FROM comments")
max_date_row = cursor.fetchone()
if not max_date_row or not max_date_row[0]:
    print("No comments found in the table.")
    cursor.close()
    conn.close()
    exit()

max_date = max_date_row[0]

# 2. Fetch sentiment totals
cursor.execute("""
    SELECT sentiment_label, COUNT(*) as total
    FROM comments
    WHERE comment_date = %s
    GROUP BY sentiment_label
""", (max_date,))
sentiment_totals = {row[0]: row[1] for row in cursor.fetchall()}

# 3. Fetch sentiment-emotion counts (for heatmap)
cursor.execute("""
    SELECT sentiment_label, emotion_label, COUNT(*) as total
    FROM comments
    WHERE comment_date = %s
    GROUP BY sentiment_label, emotion_label
""", (max_date,))
heatmap_rows = cursor.fetchall()

# 4. Insert/Update into sentiment_emotion_heatmap
for row in heatmap_rows:
    sentiment, emotion, count = row
    total_sentiment = sentiment_totals.get(sentiment, 0)
    percentage = round((count / total_sentiment) * 100, 2) if total_sentiment > 0 else 0.0
    cursor.execute("""
        INSERT INTO daily_sentiment_emotion_heatmap
            (comment_date, sentiment_label, emotion_label, count, percentage, created_at)
        VALUES (%s, %s, %s, %s, %s, NOW())
        ON DUPLICATE KEY UPDATE
            count = VALUES(count),
            percentage = VALUES(percentage),
            created_at = NOW()
    """, (max_date, sentiment, emotion, count, percentage))
conn.commit()
cursor.close()
conn.close()
print(f"Heatmap data populated for date: {max_date}")
