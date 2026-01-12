from sqlalchemy import Column, Integer, String, Float, DateTime, JSON
from sqlalchemy.ext.declarative import declarative_base
from datetime import datetime

Base = declarative_base()


class ClassificationResult(Base):
    __tablename__ = "classification_results"
    
    id = Column(Integer,primary_key=True, index=True)
    filename = Column(String, index=True)
    file_path = Column(String)
    nsfw_score = Column(String)
    nsfw_class = Column(String)
    is_nsfw = Column(String)
    general_predictions = Column(JSON)
    top_prediction = Column(String)
    confidence = Column(Float)
    created_at = Column(DateTime, default=datetime.utcnow)


    def to_dict(self):
        return {
            "id": self.id,
            "filename": self.filename,
            "nsfw_score": self.nsfw_score,
            "nsfw_class": self.nsfw_class,
            "is_nsfw": self.is_nsfw,
            "general_prediction": self.general_predictions,
            "top_prediction": self.top_prediction,
            "confidence": self.confidence,
            "created_at": self.created_at.isoformat() if self.created_at else None
        }