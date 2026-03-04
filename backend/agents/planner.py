"""
Planner Agent
Creates day-wise itineraries based on destination and preferences
"""

from typing import Dict, Any, List
from datetime import datetime, timedelta

from agents.base import BaseAgent
from models.itinerary import Itinerary, DayPlan, Activity, ActivityType


class PlannerAgent(BaseAgent):
    """
    The Planner Agent creates detailed day-wise itineraries.
    It considers:
    - Destination characteristics
    - Trip duration
    - User interests
    - Travel style (luxury, budget, adventure, relaxed)
    """

    def __init__(self, session_store):
        super().__init__(name="Planner", session_store=session_store)

        # Pre-built itinerary templates for common destinations
        self.destination_templates = self._load_destination_templates()

    def _load_destination_templates(self) -> Dict[str, Dict]:
        """Load template data for popular destinations"""
        return {
            "paris": {
                "name": "Paris, France",
                "activities": {
                    "museums": [
                        {"name": "Louvre Museum", "duration": "3-4 hours", "area": "1st arrondissement"},
                        {"name": "Musée d'Orsay", "duration": "2-3 hours", "area": "7th arrondissement"},
                        {"name": "Centre Pompidou", "duration": "2 hours", "area": "4th arrondissement"},
                    ],
                    "food": [
                        {"name": "Le Marais Food Tour", "duration": "3 hours", "area": "Le Marais"},
                        {"name": "Latin Quarter Dining", "duration": "2 hours", "area": "5th arrondissement"},
                        {"name": "Montmartre Café Experience", "duration": "2 hours", "area": "18th arrondissement"},
                    ],
                    "history": [
                        {"name": "Notre-Dame Cathedral", "duration": "1 hour", "area": "Île de la Cité"},
                        {"name": "Sainte-Chapelle", "duration": "1 hour", "area": "Île de la Cité"},
                        {"name": "Arc de Triomphe", "duration": "1 hour", "area": "8th arrondissement"},
                    ],
                    "nature": [
                        {"name": "Luxembourg Gardens", "duration": "2 hours", "area": "6th arrondissement"},
                        {"name": "Tuileries Garden", "duration": "1 hour", "area": "1st arrondissement"},
                        {"name": "Parc des Buttes-Chaumont", "duration": "2 hours", "area": "19th arrondissement"},
                    ],
                    "nightlife": [
                        {"name": "Moulin Rouge", "duration": "3 hours", "area": "18th arrondissement"},
                        {"name": "Le Marais Bars", "duration": "3 hours", "area": "Le Marais"},
                        {"name": "Saint-Germain Jazz Clubs", "duration": "3 hours", "area": "6th arrondissement"},
                    ],
                },
                "day_themes": [
                    "Historic Heart & Icons",
                    "Art & Culture",
                    "Local Life & Hidden Gems"
                ]
            },
            "london": {
                "name": "London, UK",
                "activities": {
                    "museums": [
                        {"name": "British Museum", "duration": "3-4 hours", "area": "Bloomsbury"},
                        {"name": "Tate Modern", "duration": "2-3 hours", "area": "Southwark"},
                        {"name": "Victoria & Albert Museum", "duration": "3 hours", "area": "South Kensington"},
                    ],
                    "food": [
                        {"name": "Borough Market Food Tour", "duration": "3 hours", "area": "Borough"},
                        {"name": "Chinatown Dining", "duration": "2 hours", "area": "Soho"},
                        {"name": "Brick Lane Curry", "duration": "2 hours", "area": "Shoreditch"},
                    ],
                    "history": [
                        {"name": "Tower of London", "duration": "3 hours", "area": "Tower Hill"},
                        {"name": "Westminster Abbey", "duration": "2 hours", "area": "Westminster"},
                        {"name": "St Paul's Cathedral", "duration": "2 hours", "area": "City of London"},
                    ],
                    "nature": [
                        {"name": "Hyde Park", "duration": "2 hours", "area": "Westminster"},
                        {"name": "Regent's Park", "duration": "2 hours", "area": "Camden"},
                        {"name": "Hampstead Heath", "duration": "3 hours", "area": "Hampstead"},
                    ],
                    "nightlife": [
                        {"name": "Soho Bars & Clubs", "duration": "4 hours", "area": "Soho"},
                        {"name": "Camden Pubs", "duration": "3 hours", "area": "Camden"},
                        {"name": "Shoreditch Nightlife", "duration": "4 hours", "area": "Shoreditch"},
                    ],
                },
                "day_themes": [
                    "Royal London & Westminster",
                    "Museums & South Bank",
                    "Markets & Modern London"
                ]
            },
            "tokyo": {
                "name": "Tokyo, Japan",
                "activities": {
                    "museums": [
                        {"name": "Tokyo National Museum", "duration": "3 hours", "area": "Ueno"},
                        {"name": "teamLab Borderless", "duration": "2-3 hours", "area": "Odaiba"},
                        {"name": "Edo-Tokyo Museum", "duration": "2 hours", "area": "Ryogoku"},
                    ],
                    "food": [
                        {"name": "Tsukiji Outer Market", "duration": "3 hours", "area": "Tsukiji"},
                        {"name": "Shibuya Ramen Street", "duration": "2 hours", "area": "Shibuya"},
                        {"name": "Ginza Fine Dining", "duration": "3 hours", "area": "Ginza"},
                    ],
                    "history": [
                        {"name": "Senso-ji Temple", "duration": "2 hours", "area": "Asakusa"},
                        {"name": "Meiji Shrine", "duration": "2 hours", "area": "Shibuya"},
                        {"name": "Imperial Palace East Gardens", "duration": "2 hours", "area": "Chiyoda"},
                    ],
                    "nature": [
                        {"name": "Shinjuku Gyoen", "duration": "2 hours", "area": "Shinjuku"},
                        {"name": "Ueno Park", "duration": "2 hours", "area": "Ueno"},
                        {"name": "Yoyogi Park", "duration": "1 hour", "area": "Shibuya"},
                    ],
                    "nightlife": [
                        {"name": "Kabukicho Entertainment District", "duration": "4 hours", "area": "Shinjuku"},
                        {"name": "Roppongi Bars", "duration": "4 hours", "area": "Roppongi"},
                        {"name": "Shibuya Nightlife", "duration": "4 hours", "area": "Shibuya"},
                    ],
                },
                "day_themes": [
                    "Traditional Tokyo & Temples",
                    "Modern Tokyo & Technology",
                    "Pop Culture & Shopping"
                ]
            },
        }

    async def execute(self, session_id: str, task_data: Dict[str, Any]) -> Itinerary:
        """
        Generate a day-wise itinerary.

        Args:
            session_id: Session identifier
            task_data: Contains destination, duration, interests, travel_style

        Returns:
            Complete Itinerary object with day plans
        """
        destination = task_data.get("destination", "Paris").lower()
        duration = task_data.get("duration_days", 3)
        interests = task_data.get("interests", [])
        travel_style = task_data.get("travel_style", "balanced")

        await self.log_action(session_id, "planning_started", {
            "destination": destination,
            "duration": duration,
            "interests": interests
        })

        # Get destination template or use default
        template = self.destination_templates.get(destination, self.destination_templates["paris"])
        destination_name = template["name"]

        # Create itinerary
        itinerary = Itinerary(
            destination=destination_name,
            duration_days=duration,
            travelers=task_data.get("travelers", 1)
        )

        # Generate day plans
        day_themes = template["day_themes"][:duration]
        while len(day_themes) < duration:
            day_themes.append(f"Explore {destination_name} - Day {len(day_themes) + 1}")

        for day_num in range(1, duration + 1):
            theme = day_themes[day_num - 1] if day_num <= len(day_themes) else f"Day {day_num}"

            day_plan = DayPlan(
                day_number=day_num,
                theme=theme,
                activities=[]
            )

            # Add activities based on interests
            activities = self._select_activities(template, interests, day_num, travel_style)
            for activity in activities:
                day_plan.add_activity(activity)

            itinerary.add_day(day_plan)

        await self.log_action(session_id, "planning_completed", {
            "days_planned": duration
        })

        return itinerary

    def _select_activities(
        self,
        template: Dict,
        interests: List[str],
        day_num: int,
        travel_style: str
    ) -> List[Activity]:
        """Select appropriate activities for the day"""
        activities = []

        # Morning activity
        activities.append(Activity(
            type=ActivityType.TRANSPORT,
            title="Morning Transfer",
            description="Start your day with a convenient transfer to your first destination",
            start_time="09:00",
            end_time="09:30"
        ))

        # Main morning activity based on interests
        interest = interests[(day_num - 1) % len(interests)] if interests else "history"
        interest_activities = template["activities"].get(interest, template["activities"]["history"])

        if interest_activities:
            act = interest_activities[(day_num - 1) % len(interest_activities)]
            activities.append(Activity(
                type=ActivityType.SIGHTSEEING,
                title=act["name"],
                description=f"Explore {act['name']} in {act['area']}",
                start_time="10:00",
                end_time="12:30",
                location=act["area"],
                cost=25.0 if travel_style == "budget" else 45.0
            ))

        # Lunch
        food_activities = template["activities"].get("food", [])
        if food_activities:
            act = food_activities[(day_num - 1) % len(food_activities)]
            activities.append(Activity(
                type=ActivityType.DINING,
                title="Local Lunch Experience",
                description=act["name"],
                start_time="13:00",
                end_time="14:30",
                location=act["area"],
                cost=20.0 if travel_style == "budget" else 50.0
            ))

        # Afternoon activity
        activities.append(Activity(
            type=ActivityType.FREE_TIME,
            title="Free Time & Exploration",
            description="Explore the neighborhood at your own pace",
            start_time="15:00",
            end_time="17:00"
        ))

        # Evening activity
        if travel_style == "nightlife" or (day_num == duration for duration in [1, 2, 3]):
            nightlife = template["activities"].get("nightlife", [])
            if nightlife:
                act = nightlife[(day_num - 1) % len(nightlife)]
                activities.append(Activity(
                    type=ActivityType.ACTIVITY,
                    title="Evening Entertainment",
                    description=act["name"],
                    start_time="19:00",
                    end_time="22:00",
                    location=act["area"],
                    cost=60.0
                ))
        else:
            activities.append(Activity(
                type=ActivityType.DINING,
                title="Dinner",
                description="Enjoy a memorable dinner at a local restaurant",
                start_time="19:00",
                end_time="21:00",
                cost=40.0 if travel_style == "budget" else 80.0
            ))

        return activities
