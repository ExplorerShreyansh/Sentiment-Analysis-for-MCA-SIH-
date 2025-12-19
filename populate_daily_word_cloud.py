import mysql.connector
import re
from collections import Counter

# DB Connection
conn = mysql.connector.connect(
    host="localhost",
    user="root",
    password="Mysqlp@ssw0rd",
    database="mca_sentiment_analysis"
)
cursor = conn.cursor(dictionary=True)

# Step 1: Get max date
cursor.execute("SELECT MAX(DATE(comment_date)) as max_date FROM comments")
result = cursor.fetchone()
max_date = result["max_date"]

if not max_date:
    print("⚠️ No comments found in table.")
    cursor.close()
    conn.close()
    exit()

print(f"📅 Processing comments for date: {max_date}")

# Step 2: Fetch comments as an iterator (streaming mode)
cursor.execute("""
    SELECT comment_text 
    FROM comments
    WHERE DATE(comment_date) = %s
""", (max_date,))

# Step 3: Tokenizer
def clean_and_tokenize(text):
    text = text.lower()
    text = re.sub(r"[^a-z\s]", " ", text)   # keep only alphabets
    tokens = text.split()
    stopwords = {"the","is","in","and","of","to","a","an","on","for","with","at","by","from"}
    return [t for t in tokens if t not in stopwords and len(t) > 2]

# Step 4: Incremental counting (doesn't store all tokens in memory)
word_counts = Counter()
total_word_count = 0

for row in cursor:   # streaming iteration
    text = row["comment_text"] or ""
    tokens = clean_and_tokenize(text)
    word_counts.update(tokens)
    total_word_count += len(tokens)

# Step 5: Pick top 20 words
top_words = word_counts.most_common(20)

# Step 6: Save into daily_wordcloud
insert_cursor = conn.cursor()
for word, freq in top_words:
    percentage = (freq / total_word_count) * 100 if total_word_count > 0 else 0.0
    insert_cursor.execute("""
        INSERT INTO daily_wordcloud (comment_date, word, count, percentage)
        VALUES (%s, %s, %s, %s)
        ON DUPLICATE KEY UPDATE 
            count = VALUES(count),
            percentage = VALUES(percentage)
    """, (max_date, word, freq, round(percentage, 2)))

conn.commit()

cursor.close()
insert_cursor.close()
conn.close()

print(f"✅ Wordcloud data saved successfully for {max_date}")
