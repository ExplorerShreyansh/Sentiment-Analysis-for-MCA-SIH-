from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from sqlalchemy import text
from app.database import get_db
from app.schemas import SentimentEmotionRequest, SummaryResponse, CategoryData, DateRangeRequest, WordCloudResponse, WordCloudData

router = APIRouter(prefix="/analysis", tags=["Analysis"])

@router.post("/summary", response_model=SummaryResponse)
def get_summary(date_range: SentimentEmotionRequest, db: Session = Depends(get_db)):
    query = text("""
        SELECT category_type, category_label, SUM(count) as total_count, AVG(percentage) as avg_percentage
        FROM daily_comment_analysis_summary
        WHERE comment_date BETWEEN :from_date AND :to_date
        GROUP BY category_type, category_label
    """)

    results = db.execute(query, {
        "from_date": date_range.from_date,
        "to_date": date_range.to_date
    }).fetchall()

    sentiment_data = []
    emotion_data = []
    highest_sentiment = None
    highest_sentiment_value = -1.0
    highest_emotion = None
    highest_emotion_value = -1.0

    for row in results:
        record = CategoryData(
            label=row.category_label,
            count=row.total_count,
            percentage=float(row.avg_percentage)
        )
        if row.category_type == "sentiment":
            sentiment_data.append(record)
            if record.percentage > highest_sentiment_value:
                highest_sentiment_value = record.percentage
                highest_sentiment = record.label
        elif row.category_type == "emotion":
            emotion_data.append(record)
            if record.percentage > highest_emotion_value:
                highest_emotion_value = record.percentage
                highest_emotion = record.label

    return SummaryResponse(
        sentiment=sentiment_data,
        emotion=emotion_data,
        highest_sentiment=highest_sentiment,
        highest_sentiment_percentage= highest_sentiment_value,
        highest_emotion=highest_emotion,
        highest_emotion_percentage=highest_emotion_value
    )

@router.post("/wordcloud", response_model=WordCloudResponse)
def get_wordcloud(date_range: DateRangeRequest, db: Session = Depends(get_db)):
    # Fetch aggregated word counts across date range
    query = text("""
        SELECT word, SUM(count) AS total_count
        FROM daily_wordcloud
        WHERE comment_date BETWEEN :from_date AND :to_date
        GROUP BY word
        ORDER BY total_count DESC
        LIMIT 20
    """)

    results = db.execute(query, {
        "from_date": date_range.from_date,
        "to_date": date_range.to_date
    }).fetchall()

    # Calculate total words to derive percentages
    total_words = sum(row.total_count for row in results)

    data = [
        WordCloudData(
            word=row.word,
            count=row.total_count,
            percentage=round((row.total_count / total_words * 100), 2) if total_words > 0 else 0.0
        )
        for row in results
    ]

    return WordCloudResponse(data=data)