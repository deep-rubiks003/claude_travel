"""
Travel Request Models
Pydantic models for parsing and validating travel requests
"""

from pydantic import BaseModel, Field
from typing import Optional, List
from datetime import datetime


class TravelPreferences(BaseModel):
    """User travel preferences"""
    budget_min: Optional[float] = None
    budget_max: Optional[float] = None
    accommodation_type: Optional[str] = None  # hotel, hostel, airbnb
    travel_style: Optional[str] = None  # luxury, budget, adventure, relaxed
    dietary_restrictions: Optional[List[str]] = []
    interests: Optional[List[str]] = []  # museums, food, nightlife, nature


class TravelRequest(BaseModel):
    """Parsed travel request from natural language"""
    user_id: str
    natural_language: str
    destination: Optional[str] = None
    start_date: Optional[datetime] = None
    end_date: Optional[datetime] = None
    duration_days: Optional[int] = None
    travelers: int = 1
    preferences: TravelPreferences = Field(default_factory=TravelPreferences)
    parsed_at: datetime = Field(default_factory=datetime.now)

    class Config:
        json_schema_extra = {
            "example": {
                "user_id": "user123",
                "natural_language": "Plan a 3-day trip to Paris next month",
                "destination": "Paris",
                "duration_days": 3,
                "travelers": 2,
                "preferences": {
                    "budget_max": 2000,
                    "travel_style": "relaxed",
                    "interests": ["museums", "food"]
                }
            }
        }
