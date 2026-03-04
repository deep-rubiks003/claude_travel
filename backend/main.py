"""
Drift MVP - Main FastAPI Application
Multi-agent AI travel execution platform
"""

from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel
from typing import Optional
import uuid
from datetime import datetime

from agents.orchestrator import OrchestratorAgent
from memory.session_store import SessionStore
from models.request import TravelRequest
from models.itinerary import Itinerary

app = FastAPI(
    title="Drift Travel API",
    description="Multi-agent AI travel execution platform",
    version="1.0.0"
)

# CORS middleware for React frontend
app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:5173", "http://localhost:3000"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Initialize core components
session_store = SessionStore()
orchestrator = OrchestratorAgent(session_store)


class TravelRequestInput(BaseModel):
    """Input model for travel requests"""
    user_id: str
    request: str
    preferences: Optional[dict] = None


class TravelResponse(BaseModel):
    """Response model for travel planning"""
    session_id: str
    status: str
    itinerary: Optional[Itinerary] = None
    message: str


class BookingRequest(BaseModel):
    """Input model for booking confirmation"""
    session_id: str
    user_id: str


class BookingResponse(BaseModel):
    """Response model for booking confirmation"""
    booking_id: str
    status: str
    confirmation_code: str
    itinerary: Itinerary
    tickets: list[dict]


@app.get("/")
async def root():
    """Health check endpoint"""
    return {"message": "Drift API is running", "version": "1.0.0"}


@app.post("/api/request", response_model=TravelResponse)
async def submit_travel_request(input_data: TravelRequestInput):
    """
    Submit a natural language travel request
    Example: "Plan a 3-day trip to Paris next month"
    """
    session_id = str(uuid.uuid4())

    # Create travel request
    travel_request = TravelRequest(
        user_id=input_data.user_id,
        natural_language=input_data.request,
        preferences=input_data.preferences or {}
    )

    # Store initial session
    session_store.create_session(
        session_id=session_id,
        user_id=input_data.user_id,
        request=travel_request
    )

    try:
        # Process through orchestrator
        itinerary = await orchestrator.process_request(
            session_id=session_id,
            request=travel_request
        )

        # Update session with itinerary
        session_store.update_session(session_id, {
            "itinerary": itinerary,
            "status": "planned"
        })

        return TravelResponse(
            session_id=session_id,
            status="planned",
            itinerary=itinerary,
            message="Your travel itinerary has been generated!"
        )

    except Exception as e:
        session_store.update_session(session_id, {"status": "error"})
        raise HTTPException(status_code=500, detail=str(e))


@app.get("/api/status/{session_id}", response_model=TravelResponse)
async def get_booking_status(session_id: str):
    """Get the current status of a travel booking session"""
    session = session_store.get_session(session_id)

    if not session:
        raise HTTPException(status_code=404, detail="Session not found")

    return TravelResponse(
        session_id=session_id,
        status=session.get("status", "unknown"),
        itinerary=session.get("itinerary"),
        message=f"Current status: {session.get('status', 'unknown')}"
    )


@app.post("/api/book", response_model=BookingResponse)
async def confirm_booking(booking_data: BookingRequest):
    """
    Confirm and finalize a booking
    Processes payment and generates tickets
    """
    session = session_store.get_session(booking_data.session_id)

    if not session or not session.get("itinerary"):
        raise HTTPException(status_code=404, detail="No itinerary found for session")

    # Generate booking confirmation
    booking_id = str(uuid.uuid4())
    confirmation_code = f"DRIFT-{booking_id[:8].upper()}"

    # Generate mock tickets
    itinerary = session["itinerary"]
    tickets = []

    # Flight ticket
    if itinerary.flights:
        tickets.append({
            "type": "flight",
            "confirmation": confirmation_code,
            "details": itinerary.flights[0],
            "qr_code": f"QR-{booking_id[:12]}"
        })

    # Hotel ticket
    if itinerary.hotels:
        tickets.append({
            "type": "hotel",
            "confirmation": confirmation_code,
            "details": itinerary.hotels[0],
            "qr_code": f"QR-{booking_id[13:25]}"
        })

    # Update session
    session_store.update_session(booking_data.session_id, {
        "status": "confirmed",
        "booking_id": booking_id,
        "confirmation_code": confirmation_code,
        "tickets": tickets,
        "booked_at": datetime.now().isoformat()
    })

    return BookingResponse(
        booking_id=booking_id,
        status="confirmed",
        confirmation_code=confirmation_code,
        itinerary=itinerary,
        tickets=tickets
    )


@app.get("/api/bookings/{user_id}")
async def get_user_bookings(user_id: str):
    """Get all bookings for a user"""
    bookings = session_store.get_user_sessions(user_id)

    return {
        "user_id": user_id,
        "bookings": [
            {
                "session_id": b["session_id"],
                "status": b.get("status"),
                "itinerary": b.get("itinerary"),
                "confirmation_code": b.get("confirmation_code")
            }
            for b in bookings
        ]
    }


if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=8000)
