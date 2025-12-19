from datetime import date, datetime
from typing import Dict, List, Optional
from pydantic import BaseModel, ConfigDict, EmailStr

# User
class UserCreate(BaseModel):
    username: str
    email: EmailStr
    password: str

class UserLogin(BaseModel):
    username: str
    password: str

class ForgotPassword(BaseModel):
    email: EmailStr

class UserResponse(BaseModel):
    id: int
    username: str
    email: EmailStr
    class Config:
        orm_mode = True

# Comment
class CommentResponse(BaseModel):
    id: int
    comment_id: str
    comment_text: str
    sentiment_label: str
    sentiment_score: float
    emotion_label: str
    emotion_score: float
    summary: Optional[str] = None
    comment_date: Optional[datetime]
    class Config:
        orm_mode = True
        
class CommentsRequest(BaseModel):
    from_date: date
    to_date: date

class paginatedCommentsRequest(BaseModel):
    from_date: date
    to_date: date
    page: int = 1
    page_size: int = 10
    sentiment: str
    emotion: str
    search: Optional[str] = None
    #status: str

"""class PaginatedCommentsResponse(BaseModel):
    page: int
    page_size: int
    total_pages: int
    total_records: int
    data: List[CommentResponse]"""

class SentimentEmotionRequest(BaseModel):
    from_date: date
    to_date: date
            
class CategoryData(BaseModel):
    label: str
    count: int
    percentage: float

class SummaryResponse(BaseModel):
    sentiment: List[CategoryData]
    emotion: List[CategoryData]
    highest_sentiment: Optional[str]
    highest_sentiment_percentage: Optional[float]
    highest_emotion: Optional[str]
    highest_emotion_percentage: Optional[float]


"""class SentimentEmotionResponse(BaseModel):
    sentiment_counts: Dict[str, int]
    sentiment_percentages: Dict[str, float]
    emotion_counts: Dict[str, int]
    emotion_percentages: Dict[str, float]
    cross_tab: Dict[str, Dict[str, int]]

    class Config:
        orm_mode = True
"""
class UpdateSentimentRequest(BaseModel):
    id: int
    updated_sentiment_label: str

class UpdateSentimentResponse(BaseModel):
    message: str

class FileUploadResponse(BaseModel):
    id: int
    file_path: str
    file_size: int
    no_of_records: int
    is_processed: bool
    created_at: datetime

    class Config:
        orm_mode = True

# Request schema
class DateRangeRequest(BaseModel):
    from_date: str
    to_date: str

# Response schema
class WordCloudData(BaseModel):
    word: str
    count: int
    percentage: float

class WordCloudResponse(BaseModel):
    data: List[WordCloudData]