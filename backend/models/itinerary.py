"""
Itinerary Models
Models for representing travel itineraries and bookings
"""

from pydantic import BaseModel, Field
from typing import Optional, List
from datetime import datetime
from enum import Enum


class ActivityType(str, Enum):
    """Types of activities"""
    SIGHTSEEING = "sightseeing"
    DINING = "dining"
    TRANSPORT = "transport"
    ACCOMMODATION = "accommodation"
    ACTIVITY = "activity"
    FREE_TIME = "free_time"


class Activity(BaseModel):
    """A single activity in the itinerary"""
    type: ActivityType
    title: str
    description: str
    start_time: Optional[str] = None
    end_time: Optional[str] = None
    location: Optional[str] = None
    cost: Optional[float] = None
    booking_required: bool = False
    notes: Optional[str] = None


class DayPlan(BaseModel):
    """A single day's plan in the itinerary"""
    day_number: int
    date: Optional[str] = None
    theme: str  # e.g., "Historic Paris", "Art & Culture"
    activities: List[Activity] = []

    def add_activity(self, activity: Activity):
        self.activities.append(activity)


class Flight(BaseModel):
    """Flight information"""
    airline: str
    flight_number: str
    departure_airport: str
    arrival_airport: str
    departure_time: str
    arrival_time: str
    duration: str
    price: float
    cabin_class: str = "economy"


class Hotel(BaseModel):
    """Hotel information"""
    name: str
    address: str
    check_in: str
    check_out: str
    room_type: str
    price_per_night: float
    total_price: float
    amenities: List[str] = []
    rating: float = 4.0


class Experience(BaseModel):
    """Curated experience/activity"""
    title: str
    type: str  # tour, workshop, show, etc.
    description: str
    location: str
    duration: str
    price: float
    rating: float = 4.5
    booking_url: Optional[str] = None


class Itinerary(BaseModel):
    """Complete travel itinerary"""
    destination: str
    duration_days: int
    start_date: Optional[str] = None
    end_date: Optional[str] = None
    travelers: int = 1
    days: List[DayPlan] = []
    flights: List[Flight] = []
    hotels: List[Hotel] = []
    experiences: List[Experience] = []
    total_estimated_cost: float = 0.0
    currency: str = "USD"
    created_at: datetime = Field(default_factory=datetime.now)

    def add_day(self, day: DayPlan):
        self.days.append(day)

    def add_flight(self, flight: Flight):
        self.flights.append(flight)

    def add_hotel(self, hotel: Hotel):
        self.hotels.append(hotel)

    def calculate_total_cost(self):
        """Calculate total estimated cost"""
        flight_cost = sum(f.price for f in self.flights)
        hotel_cost = sum(h.total_price for h in self.hotels)
        activity_cost = sum(
            a.cost for d in self.days for a in d.activities if a.cost
        )
        self.total_estimated_cost = flight_cost + hotel_cost + activity_cost
        return self.total_estimated_cost

    class Config:
        json_schema_extra = {
            "example": {
                "destination": "Paris, France",
                "duration_days": 3,
                "travelers": 2,
                "days": [
                    {
                        "day_number": 1,
                        "theme": "Arrival & Historic Center",
                        "activities": [
                            {
                                "type": "transport",
                                "title": "Airport Transfer",
                                "description": "Take RER B train to city center"
                            }
                        ]
                    }
                ],
                "total_estimated_cost": 1500.00
            }
        }
