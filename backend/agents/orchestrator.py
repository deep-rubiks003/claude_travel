"""
Orchestrator Agent
Core agent that analyzes requests and coordinates specialist agents
"""

import re
from typing import Dict, Any, List
from datetime import datetime

from agents.base import BaseAgent
from agents.planner import PlannerAgent
from agents.booking import BookingAgent
from agents.experience import ExperienceAgent
from agents.transaction import TransactionAgent
from models.itinerary import Itinerary, DayPlan, Activity, ActivityType


class OrchestratorAgent(BaseAgent):
    """
    The Orchestrator is the brain of the Drift platform.
    It:
    1. Parses natural language requests
    2. Extracts intent and entities
    3. Decomposes requests into tasks
    4. Coordinates specialist agents
    5. Aggregates results into final output
    """

    def __init__(self, session_store):
        super().__init__(name="Orchestrator", session_store=session_store)

        # Initialize specialist agents
        self.planner = PlannerAgent(session_store)
        self.booking = BookingAgent(session_store)
        self.experience = ExperienceAgent(session_store)
        self.transaction = TransactionAgent(session_store)

        # Destination patterns for extraction
        self.destination_patterns = [
            r"to\s+([A-Z][a-z]+(?:\s+[A-Z][a-z]+)*)",  # "to Paris"
            r"in\s+([A-Z][a-z]+(?:\s+[A-Z][a-z]+)*)",  # "in London"
            r"visit\s+([A-Z][a-z]+(?:\s+[A-Z][a-z]+)*)",  # "visit Tokyo"
        ]

        # Duration patterns
        self.duration_patterns = [
            r"(\d+)\s*-?\s*(?:day|days?)",  # "3 days" or "3-day"
            r"for\s+(\d+)\s*(?:day|days?)",  # "for 5 days"
        ]

    async def process_request(self, session_id: str, request) -> Itinerary:
        """
        Main entry point for processing travel requests.

        Flow:
        1. Parse natural language
        2. Create itinerary with Planner
        3. Find flights/hotels with Booking
        4. Add experiences
        5. Return complete itinerary
        """
        await self.log_action(session_id, "started", {"request": request.natural_language})

        # Step 1: Parse the request
        parsed = await self._parse_request(request)
        await self.log_action(session_id, "parsed", parsed)

        # Step 2: Generate itinerary with Planner Agent
        itinerary = await self.planner.execute(session_id, {
            "destination": parsed.get("destination"),
            "duration_days": parsed.get("duration_days", 3),
            "interests": parsed.get("interests", []),
            "travel_style": parsed.get("travel_style", "balanced")
        })

        # Step 3: Find flights and hotels with Booking Agent
        booking_data = await self.booking.execute(session_id, {
            "destination": parsed.get("destination"),
            "duration_days": parsed.get("duration_days", 3),
            "travelers": request.travelers
        })

        # Add flights and hotels to itinerary
        for flight in booking_data.get("flights", []):
            itinerary.add_flight(flight)
        for hotel in booking_data.get("hotels", []):
            itinerary.add_hotel(hotel)

        # Step 4: Add curated experiences
        experiences = await self.experience.execute(session_id, {
            "destination": parsed.get("destination"),
            "interests": parsed.get("interests", []),
            "duration_days": parsed.get("duration_days", 3)
        })

        itinerary.experiences = experiences.get("experiences", [])

        # Step 5: Calculate total cost
        itinerary.calculate_total_cost()

        await self.log_action(session_id, "completed", {
            "destination": itinerary.destination,
            "total_cost": itinerary.total_estimated_cost
        })

        return itinerary

    async def _parse_request(self, request) -> Dict[str, Any]:
        """
        Extract structured data from natural language request.

        Example: "Plan a 3-day trip to Paris next month"
        Extracts: destination=Paris, duration_days=3
        """
        text = request.natural_language.lower()
        original_text = request.natural_language

        result = {
            "destination": None,
            "duration_days": 3,  # Default
            "interests": [],
            "travel_style": "balanced",
            "raw_text": original_text
        }

        # Extract destination
        for pattern in self.destination_patterns:
            match = re.search(pattern, original_text, re.IGNORECASE)
            if match:
                result["destination"] = match.group(1).strip()
                break

        # If no destination found with patterns, try simple extraction
        if not result["destination"]:
            # Look for common city names after prepositions
            words = original_text.split()
            for i, word in enumerate(words):
                if word.lower() in ["to", "in", "at", "visit"]:
                    if i + 1 < len(words):
                        potential = words[i + 1].strip(",.!?")
                        if potential[0].isupper():
                            result["destination"] = potential
                            break

        # Extract duration
        for pattern in self.duration_patterns:
            match = re.search(pattern, text, re.IGNORECASE)
            if match:
                result["duration_days"] = int(match.group(1))
                break

        # Extract interests
        interest_keywords = {
            "museum": "museums",
            "art": "art",
            "food": "food",
            "restaurant": "food",
            "nightlife": "nightlife",
            "bar": "nightlife",
            "club": "nightlife",
            "nature": "nature",
            "hiking": "nature",
            "beach": "nature",
            "shopping": "shopping",
            "history": "history",
            "culture": "history"
        }

        for keyword, interest in interest_keywords.items():
            if keyword in text:
                if interest not in result["interests"]:
                    result["interests"].append(interest)

        # Extract travel style
        if any(word in text for word in ["luxury", "premium", "5-star"]):
            result["travel_style"] = "luxury"
        elif any(word in text for word in ["budget", "cheap", "affordable"]):
            result["travel_style"] = "budget"
        elif any(word in text for word in ["adventure", "active", "hiking"]):
            result["travel_style"] = "adventure"
        elif any(word in text for word in ["relaxed", "chill", "leisure"]):
            result["travel_style"] = "relaxed"

        # Default destination if none found
        if not result["destination"]:
            result["destination"] = "Paris"  # Default for demo

        return result

    async def execute(self, session_id: str, task_data: Dict[str, Any]) -> Dict[str, Any]:
        """Execute orchestrator task (alias for process_request)"""
        request = task_data.get("request")
        if request:
            itinerary = await self.process_request(session_id, request)
            return {
                "status": "completed",
                "itinerary": itinerary
            }
        return {"status": "error", "message": "No request provided"}
