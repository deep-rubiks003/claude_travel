"""
Booking Agent
Connects to flight and hotel APIs for real-time availability
"""

from typing import Dict, Any, List
from datetime import datetime, timedelta

from agents.base import BaseAgent
from models.itinerary import Flight, Hotel


class BookingAgent(BaseAgent):
    """
    The Booking Agent handles flight and hotel reservations.
    In MVP: Uses mock data. Production: Connects to real APIs.
    """

    def __init__(self, session_store):
        super().__init__(name="Booking", session_store=session_store)

    async def execute(self, session_id: str, task_data: Dict[str, Any]) -> Dict[str, Any]:
        """
        Find and reserve flights and hotels.

        Args:
            session_id: Session identifier
            task_data: Contains destination, duration, travelers

        Returns:
            Dictionary with flights and hotels lists
        """
        destination = task_data.get("destination", "Paris")
        duration = task_data.get("duration_days", 3)
        travelers = task_data.get("travelers", 1)

        await self.log_action(session_id, "booking_search_started", {
            "destination": destination,
            "duration": duration,
            "travelers": travelers
        })

        # Generate mock flights and hotels
        flights = self._generate_flights(destination, travelers)
        hotels = self._generate_hotels(destination, duration, travelers)

        await self.log_action(session_id, "booking_completed", {
            "flights_found": len(flights),
            "hotels_found": len(hotels)
        })

        return {
            "flights": flights,
            "hotels": hotels
        }

    def _generate_flights(self, destination: str, travelers: int) -> List[Flight]:
        """Generate mock flight options"""
        # Mock flight data - in production, this would call real APIs
        base_prices = {
            "paris": 450,
            "london": 380,
            "tokyo": 850,
            "new york": 320,
            "dubai": 600,
        }

        price = base_prices.get(destination.lower(), 500)

        return [
            Flight(
                airline="Air France",
                flight_number="AF1234",
                departure_airport="JFK",
                arrival_airport="CDG" if destination.lower() == "paris" else "LHR",
                departure_time="2026-04-15T18:30:00",
                arrival_time="2026-04-16T08:00:00",
                duration="7h 30m",
                price=price,
                cabin_class="economy"
            ),
            Flight(
                airline="Delta",
                flight_number="DL5678",
                departure_airport="JFK",
                arrival_airport="CDG" if destination.lower() == "paris" else "LHR",
                departure_time="2026-04-15T20:00:00",
                arrival_time="2026-04-16T09:30:00",
                duration="7h 30m",
                price=price + 120,
                cabin_class="premium"
            )
        ]

    def _generate_hotels(
        self,
        destination: str,
        duration: int,
        travelers: int
    ) -> List[Hotel]:
        """Generate mock hotel options"""
        base_prices = {
            "paris": 150,
            "london": 180,
            "tokyo": 140,
            "new york": 200,
            "dubai": 170,
        }

        price_per_night = base_prices.get(destination.lower(), 150)
        total_price = price_per_night * duration

        return [
            Hotel(
                name=f"Grand Hotel {destination.title()}",
                address=f"123 Main Street, {destination}",
                check_in="2026-04-16",
                check_out=f"2026-04-{16 + duration}",
                room_type="Deluxe Double Room",
                price_per_night=price_per_night,
                total_price=total_price,
                amenities=["WiFi", "Breakfast", "Gym", "Concierge"],
                rating=4.5
            ),
            Hotel(
                name=f"Budget Stay {destination.title()}",
                address=f"456 Side Street, {destination}",
                check_in="2026-04-16",
                check_out=f"2026-04-{16 + duration}",
                room_type="Standard Room",
                price_per_night=int(price_per_night * 0.6),
                total_price=int(total_price * 0.6),
                amenities=["WiFi", "24h Reception"],
                rating=3.5
            ),
            Hotel(
                name=f"Luxury Palace {destination.title()}",
                address=f"1 Avenue de Luxe, {destination}",
                check_in="2026-04-16",
                check_out=f"2026-04-{16 + duration}",
                room_type="Executive Suite",
                price_per_night=int(price_per_night * 2.5),
                total_price=int(total_price * 2.5),
                amenities=["WiFi", "Spa", "Pool", "Fine Dining", "Butler Service"],
                rating=5.0
            )
        ]
