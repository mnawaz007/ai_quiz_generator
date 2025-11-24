from pydantic import BaseModel, Field
from typing import List, Dict, Optional
from datetime import datetime

class SourceDocument(BaseModel):
    """Represents the content provided by the user."""
    file_path: str
    raw_text: str
    cleaned_text: str
    detected_topics: List[str] = Field(default_factory=list)

class Question(BaseModel):
    """Represents a single question in a quiz."""
    question_text: str
    question_type: str = Field(pattern="^(mcq|true_false)$")
    difficulty: str = Field(pattern="^(easy|medium|hard)$")
    options: List[str] = Field(default_factory=list) # For MCQs, empty for True/False
    correct_answer: str

class Quiz(BaseModel):
    """Represents the final collection of questions to be delivered to the user."""
    questions: List[Question] = Field(default_factory=list)
    answer_keys: Dict[int, List[str]] = Field(default_factory=dict) # Key is question number after which answer key is inserted

class GeneratedQuestionHash(BaseModel):
    """A record used to ensure question uniqueness across multiple runs."""
    question_hash: str = Field(primary_key=True)
    created_at: datetime = Field(default_factory=datetime.now)

