"""
Experience Agent
Suggests curated, personalized activities tailored to the trip profile
"""

from typing import Dict, Any, List
import random

from agents.base import BaseAgent
from models.itinerary import Experience


class ExperienceAgent(BaseAgent):
    """
    The Experience Agent curates personalized activities and experiences.
    It matches user interests with local attractions, tours, and events.
    """

    def __init__(self, session_store):
        super().__init__(name="Experience", session_store=session_store)

        # Experience database by destination
        self.experiences_db = self._load_experiences()

    def _load_experiences(self) -> Dict[str, List[Dict]]:
        """Load curated experiences by destination"""
        return {
            "paris": [
                {
                    "title": "Skip-the-Line Louvre Guided Tour",
                    "type": "tour",
                    "description": "Expert-led tour of the world's largest art museum",
                    "location": "Louvre Museum, Paris",
                    "duration": "3 hours",
                    "price": 65.0,
                    "rating": 4.8
                },
                {
                    "title": "Seine River Dinner Cruise",
                    "type": "cruise",
                    "description": "Romantic evening cruise with gourmet French dinner",
                    "location": "Port de la Bourdonnais, Paris",
                    "duration": "2.5 hours",
                    "price": 89.0,
                    "rating": 4.6
                },
                {
                    "title": "Versailles Palace & Gardens Day Trip",
                    "type": "day_trip",
                    "description": "Full-day excursion to the opulent Palace of Versailles",
                    "location": "Versailles",
                    "duration": "8 hours",
                    "price": 95.0,
                    "rating": 4.7
                },
                {
                    "title": "French Pastry Making Class",
                    "type": "workshop",
                    "description": "Learn to make macarons and croissants with a master chef",
                    "location": "Le Cordon Bleu, Paris",
                    "duration": "3 hours",
                    "price": 120.0,
                    "rating": 4.9
                },
                {
                    "title": "Montmartre & Sacré-Cœur Walking Tour",
                    "type": "tour",
                    "description": "Explore the artistic heart of Paris with a local guide",
                    "location": "Montmartre, Paris",
                    "duration": "2 hours",
                    "price": 35.0,
                    "rating": 4.5
                },
            ],
            "london": [
                {
                    "title": "Tower of London & Crown Jewels Tour",
                    "type": "tour",
                    "description": "See the Crown Jewels and learn about 1000 years of history",
                    "location": "Tower of London",
                    "duration": "3 hours",
                    "price": 45.0,
                    "rating": 4.7
                },
                {
                    "title": "West End Theatre Show",
                    "type": "show",
                    "description": "Premium tickets to a hit West End musical",
                    "location": "West End, London",
                    "duration": "3 hours",
                    "price": 85.0,
                    "rating": 4.8
                },
                {
                    "title": "British Museum Highlights Tour",
                    "type": "tour",
                    "description": "Guided tour of the museum's greatest treasures",
                    "location": "British Museum",
                    "duration": "2 hours",
                    "price": 30.0,
                    "rating": 4.6
                },
                {
                    "title": "Traditional Afternoon Tea Experience",
                    "type": "dining",
                    "description": "Classic afternoon tea at a historic hotel",
                    "location": "The Ritz London",
                    "duration": "1.5 hours",
                    "price": 65.0,
                    "rating": 4.7
                },
            ],
            "tokyo": [
                {
                    "title": "Traditional Tea Ceremony Experience",
                    "type": "workshop",
                    "description": "Learn the art of Japanese tea ceremony",
                    "location": "Asakusa, Tokyo",
                    "duration": "1.5 hours",
                    "price": 55.0,
                    "rating": 4.8
                },
                {
                    "title": "Tsukiji Sushi Making Class",
                    "type": "workshop",
                    "description": "Learn to make sushi from a master chef",
                    "location": "Tsukiji, Tokyo",
                    "duration": "2 hours",
                    "price": 90.0,
                    "rating": 4.9
                },
                {
                    "title": "Mt. Fuji & Hakone Day Tour",
                    "type": "day_trip",
                    "description": "Full-day excursion to iconic Mt. Fuji",
                    "location": "Mt. Fuji",
                    "duration": "12 hours",
                    "price": 130.0,
                    "rating": 4.7
                },
                {
                    "title": "Akihabara Anime & Gaming Tour",
                    "type": "tour",
                    "description": "Explore Tokyo's anime and gaming culture",
                    "location": "Akihabara, Tokyo",
                    "duration": "3 hours",
                    "price": 45.0,
                    "rating": 4.5
                },
            ],
        }

    async def execute(self, session_id: str, task_data: Dict[str, Any]) -> Dict[str, Any]:
        """
        Generate personalized experience recommendations.

        Args:
            session_id: Session identifier
            task_data: Contains destination, interests, duration

        Returns:
            Dictionary with experiences list
        """
        destination = task_data.get("destination", "Paris").lower()
        interests = task_data.get("interests", [])
        duration = task_data.get("duration_days", 3)

        await self.log_action(session_id, "experience_search_started", {
            "destination": destination,
            "interests": interests
        })

        # Get experiences for destination
        experiences_list = self.experiences_db.get(destination, self.experiences_db["paris"])

        # Select experiences based on interests and duration
        # Recommend 1-2 experiences per day
        num_experiences = min(duration * 2, len(experiences_list))
        selected = experiences_list[:num_experiences]

        # Convert to Experience objects
        experiences = [
            Experience(
                title=exp["title"],
                type=exp["type"],
                description=exp["description"],
                location=exp["location"],
                duration=exp["duration"],
                price=exp["price"],
                rating=exp["rating"]
            )
            for exp in selected
        ]

        await self.log_action(session_id, "experience_search_completed", {
            "experiences_found": len(experiences)
        })

        return {"experiences": experiences}
