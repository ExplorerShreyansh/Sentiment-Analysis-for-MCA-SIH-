from datetime import date, datetime, timedelta
from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy import func
from sqlalchemy.orm import Session
from .. import models, schemas
from ..database import get_db
from typing import List

router = APIRouter(prefix="/comments", tags=["Comments"])

@router.get("/", response_model=List[schemas.CommentResponse])
def get_all_comments(db: Session = Depends(get_db)):
    return db.query(models.CommentAnalysis).all()

@router.get("/{comment_id}", response_model=schemas.CommentResponse)
def get_comment(comment_id: str, db: Session = Depends(get_db)):
    return db.query(models.CommentAnalysis).filter(models.CommentAnalysis.comment_id == comment_id).first()

"""@router.post("/all", response_model=List[schemas.CommentResponse])
def get_comment(request: schemas.CommentsRequest, db: Session = Depends(get_db)):
    try:
        from_date = datetime.combine(request.from_date, datetime.min.time())
        to_date = datetime.combine(request.to_date, datetime.max.time())
    except Exception:
        raise HTTPException(status_code=400, detail="Invalid date format. Use YYYY-MM-DD.")
    return db.query(models.CommentAnalysis).filter(models.CommentAnalysis.comment_date >= from_date,
           models.CommentAnalysis.comment_date <= to_date).all()    
"""
@router.post("/paginated")
def get_paginated_comments(request: schemas.paginatedCommentsRequest, db: Session = Depends(get_db)):
    print(request)
    if request.page < 1 or request.page_size < 1:
        raise HTTPException(status_code=400, detail="page and page_size must be positive integers")
    try:
        from_date = datetime.combine(request.from_date, datetime.min.time())
        to_date = datetime.combine(request.to_date, datetime.max.time())
    except Exception:
        raise HTTPException(status_code=400, detail="Invalid date format. Use YYYY-MM-DD.")
    
    filters = [
        models.CommentAnalysis.comment_date >= from_date,
        models.CommentAnalysis.comment_date <= to_date
    ]
    if request.sentiment.lower() != "all":
        filters.append(models.CommentAnalysis.sentiment_label == request.sentiment)
    if request.emotion.lower() != "all":
        filters.append(models.CommentAnalysis.emotion_label == request.emotion)
    if request.search:
        filters.append(models.CommentAnalysis.comment_text.ilike(f"%{request.search}%"))


    # 1. Count total records
    total_records = (
        db.query(func.count(models.CommentAnalysis.id))
        .filter(*filters)
        .scalar()
    )

    if total_records == 0:
        return {
            "page": request.page,
            "page_size": request.page_size,
            "total_pages": 0,
            "total_records": 0,
            "data": []
        }

    # 2. Calculate pagination
    total_pages = (total_records + request.page_size - 1) // request.page_size
    offset = (request.page - 1) * request.page_size
    
    # 3. Fetch page records
    comments = (
        db.query(models.CommentAnalysis)
        .filter(*filters)
        .order_by(models.CommentAnalysis.comment_date.asc())
        .offset(offset)
        .limit(request.page_size)
        .all()
    )

    # 4. Response
    return {
        "page": request.page,
        "page_size": request.page_size,
        "total_pages": total_pages,
        "total_records": total_records,
        "data": comments
    }
"""@router.post("/chart_data", response_model=schemas.SentimentEmotionResponse)
def get_sentiment_emotion_analysis(
    #date_range: dict,  # Expect {"from_date": "YYYY-MM-DD", "to_date": "YYYY-MM-DD"}
    request: schemas.SentimentEmotionRequest,
    db: Session = Depends(get_db)
):
    try:
        #from_date = datetime.fromisoformat(date_range["from_date"])
        #to_date = datetime.fromisoformat(date_range["to_date"])+ timedelta(days=1)
        from_date = datetime.combine(request.from_date, datetime.min.time())
        to_date = datetime.combine(request.to_date, datetime.max.time())
    except Exception:
        raise HTTPException(status_code=400, detail="Invalid date format. Use YYYY-MM-DD.")

    # Single optimized query
    query = (
        db.query(
            models.CommentAnalysis.sentiment_label,
            models.CommentAnalysis.emotion_label,
            func.count(models.CommentAnalysis.id).label("count")
        )
        .filter(models.CommentAnalysis.comment_date >= from_date,
                models.CommentAnalysis.comment_date <= to_date)
        .group_by(models.CommentAnalysis.sentiment_label,
                  models.CommentAnalysis.emotion_label)
        .all()
    )

    if not query:
        raise HTTPException(status_code=404, detail="No comments found for given date range")

    sentiment_counts = {}
    emotion_counts = {}
    cross_tab = {}

    for sentiment, emotion, count in query:
        # Sentiment counts
        if sentiment:
            sentiment_counts[sentiment] = sentiment_counts.get(sentiment, 0) + count

        # Emotion counts
        if emotion:
            emotion_counts[emotion] = emotion_counts.get(emotion, 0) + count

        # Cross-tab (matrix sentiment vs emotion)
        if sentiment not in cross_tab:
            cross_tab[sentiment] = {}
        cross_tab[sentiment][emotion] = count

    # Percentages
    total_sentiments = sum(sentiment_counts.values())
    total_emotions = sum(emotion_counts.values())

    sentiment_percentages = {
        label: round((count / total_sentiments) * 100, 2)
        for label, count in sentiment_counts.items()
    }

    emotion_percentages = {
        label: round((count / total_emotions) * 100, 2)
        for label, count in emotion_counts.items()
    }

    return {
        "sentiment_counts": sentiment_counts,
        "sentiment_percentages": sentiment_percentages,
        "emotion_counts": emotion_counts,
        "emotion_percentages": emotion_percentages,
        "cross_tab": cross_tab  # ✅ New addition
    }
"""
@router.post("/update-sentiment", response_model=schemas.UpdateSentimentResponse)
def update_sentiment(request: schemas.UpdateSentimentRequest, db: Session = Depends(get_db)):
    # Fetch comment
    comment = db.query(models.CommentAnalysis).filter(models.CommentAnalysis.id == request.id).first()
    if not comment:
        raise HTTPException(status_code=404, detail="Comment not found")

    old_label = comment.sentiment_label
    new_label = request.updated_sentiment_label
    
    if old_label == new_label:
        return {"message": "No change in sentiment label"}
    
    # Update comments table
    comment.sentiment_label = new_label
    db.add(comment)

    # Check if entry exists in training_comments
    training_entry = db.query(models.TrainingComment).filter(models.TrainingComment.comment_id == comment.id).first()

    if training_entry:
        # If initial = updated → delete record
        if training_entry.initial_sentiment_label == new_label:
            db.delete(training_entry)
        else:
        # Update existing record
            training_entry.updated_sentiment_label = new_label
            db.add(training_entry)

    else:
        # Insert only if initial != updated
        if old_label != new_label:
            training_entry = models.TrainingComment(
                comment_id=comment.id,
                comment_text=comment.comment_text,
                initial_sentiment_label=old_label,
                updated_sentiment_label=new_label
            )
            db.add(training_entry)

    db.commit()
    db.refresh(comment)

    return {"message": f"Sentiment updated for comment id {comment.id}"}
