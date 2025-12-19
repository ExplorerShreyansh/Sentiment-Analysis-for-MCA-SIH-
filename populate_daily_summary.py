import mysql.connector
from datetime import date

def populate_daily_summary():
    conn = mysql.connector.connect(
        host="localhost",
        user="root",
        password="Mysqlp@ssw0rd",
        database="mca_sentiment_analysis"
    )
    cur = conn.cursor()

    #today = date.today()
    # Get latest date from comments
    cur.execute("SELECT MAX(DATE(comment_date)) FROM comments")
    latest_date = cur.fetchone()[0]


    # 1️⃣ Fetch sentiment + emotion counts in one query
    cur.execute("""
        SELECT 'sentiment' AS category_type, sentiment_label AS category_label, COUNT(*) AS cnt
        FROM comments
        WHERE DATE(comment_date) = %s
        GROUP BY sentiment_label

        UNION ALL

        SELECT 'emotion' AS category_type, emotion_label AS category_label, COUNT(*) AS cnt
        FROM comments
        WHERE DATE(comment_date) = %s
        GROUP BY emotion_label
    """, (latest_date, latest_date))

    rows = cur.fetchall()

    if not rows:
        print("⚠️ No comments found for today, skipping summary.")
        return

    # 2️⃣ Separate totals by type
    sentiment_counts = {label: cnt for cat, label, cnt in rows if cat == "sentiment"}
    emotion_counts   = {label: cnt for cat, label, cnt in rows if cat == "emotion"}

    total_comments = sum(sentiment_counts.values())

    if total_comments == 0:
        print("⚠️ No sentiment data, skipping summary.")
        return

    # 3️⃣ Compute percentages
    sentiment_percentages = {k: round((v / total_comments) * 100, 2) for k, v in sentiment_counts.items()}
    emotion_percentages   = {k: round((v / total_comments) * 100, 2) for k, v in emotion_counts.items()}

    # 4️⃣ Insert/Update in daily_summary (sentiment + emotion loop combined)
    for category_type, category_counts, category_perc in [
        ("sentiment", sentiment_counts, sentiment_percentages),
        ("emotion", emotion_counts, emotion_percentages),
    ]:
        for label, count in category_counts.items():
            cur.execute("""
                INSERT INTO daily_comment_analysis_summary 
                    (comment_date, category_type, category_label, count, percentage, created_at)
                VALUES (%s, %s, %s, %s, %s, NOW())
                ON DUPLICATE KEY UPDATE 
                    count = VALUES(count),
                    percentage = VALUES(percentage),
                    created_at = NOW()
            """, (latest_date, category_type, label, count, category_perc[label]))

    conn.commit()
    cur.close()
    conn.close()
    print("✅ Daily summary populated successfully for", latest_date)

if __name__ == "__main__":
    populate_daily_summary()

