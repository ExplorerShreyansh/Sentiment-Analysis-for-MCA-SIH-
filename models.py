from sqlalchemy import DECIMAL, BigInteger, Boolean, Column, Date, DateTime, ForeignKey, Integer, String, Text, Float, TIMESTAMP, UniqueConstraint, func, Enum
from .database import Base
from datetime import datetime, timezone

class User(Base):
    __tablename__ = "users"

    id = Column(Integer, primary_key=True, index=True)
    username = Column(String(50), unique=True, index=True, nullable=False)
    email = Column(String(100), unique=True, nullable=False)
    password = Column(String(255), nullable=False)

class CommentAnalysis(Base):
    __tablename__ = "comments"

    id = Column(Integer, primary_key=True, index=True)
    comment_id = Column(String(20), unique=True, nullable=False)
    comment_text = Column(Text, nullable=False)
    sentiment_label = Column(String(20))
    sentiment_score = Column(Float)
    emotion_label = Column(String(30))
    emotion_score = Column(Float)
    summary = Column(Text)
    comment_date = Column(TIMESTAMP)
    analysis_timestamp = Column(TIMESTAMP, default=datetime.now(timezone.utc))

class DailyCommentAnalysisSummary(Base):
    __tablename__ = "daily_comment_analysis_summary"
    id = Column(Integer, primary_key=True, autoincrement=True)
    comment_date = Column(Date, nullable=False)
    category_type = Column(Enum("sentiment", "emotion"), nullable=False)
    category_label = Column(String(50), nullable=False)
    count = Column(Integer, default=0)
    percentage = Column(DECIMAL(5,2), default=0.00)
    created_at = Column(TIMESTAMP, server_default=func.now())
    __table_args__ = (
        UniqueConstraint("comment_date", "category_type", "category_label", name="uq_analysis"),
    )

class DailySentimentEmotionHeatmap(Base): #table for the heatmap
    __tablename__ = "daily_sentiment_emotion_heatmap"
    id = Column(Integer, primary_key=True, autoincrement=True)
    comment_date = Column(Date, nullable=False)
    sentiment_label  = Column(String(50), nullable=False)        # POSITIVE / NEGATIVE / NEUTRAL
    emotion_label  = Column(String(50), nullable=False)          # joy, sadness, anger, etc.
    count = Column(Integer, default=0)
    percentage = Column(DECIMAL(5,2), default=0.00)
    created_at = Column(TIMESTAMP, server_default=func.now())
    __table_args__ = (
        UniqueConstraint("comment_date", "sentiment_label", "emotion_label", name="uq_heatmap"),
    )

class DailyWordCloud(Base):
    __tablename__ = "daily_wordcloud"

    id = Column(Integer, primary_key=True, index=True)
    comment_date = Column(Date, nullable=False)
    word = Column(String(100), nullable=False)
    count = Column(Integer, default=0)
    percentage = Column(DECIMAL(5,2), default=0.00)
    created_at = Column(TIMESTAMP, server_default=func.now())
    __table_args__ = (
        UniqueConstraint("comment_date", "word", name="uq_wordcloud"),
    )

class TrainingComment(Base):
    __tablename__ = "training_comments"

    id = Column(Integer, primary_key=True, index=True)
    comment_id = Column(Integer, ForeignKey("comments.id"), unique=True, nullable=False)
    comment_text = Column(Text, nullable=False)
    initial_sentiment_label = Column(String(50), nullable=False)
    updated_sentiment_label = Column(String(50), nullable=False)
    created_at = Column(TIMESTAMP, default=func.now())

class UploadedFile(Base):
    __tablename__ = "uploaded_files"

    id = Column(Integer, primary_key=True, index=True)
    file_path = Column(String(255), nullable=False)
    file_size = Column(BigInteger, nullable=False)
    no_of_records = Column(Integer, nullable=False)
    is_processed = Column(Boolean, default=False)
    processing_date = Column(DateTime, nullable=True)
    created_at = Column(DateTime, server_default=func.now())