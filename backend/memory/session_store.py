"""
Session Store - Simulated Cosmos DB
Handles session memory, user preferences, and live booking state
"""

from typing import Dict, Any, List, Optional
from datetime import datetime
import json


class SessionStore:
    """
    In-memory session store simulating Azure Cosmos DB.
    In production, this would connect to actual Cosmos DB instance.
    """

    def __init__(self):
        # Simulated Cosmos DB containers
        self._sessions: Dict[str, Dict[str, Any]] = {}
        self._user_preferences: Dict[str, Dict[str, Any]] = {}
        self._agent_logs: Dict[str, List[Dict[str, Any]]] = {}

    def create_session(
        self,
        session_id: str,
        user_id: str,
        request: Any
    ) -> Dict[str, Any]:
        """Create a new session"""
        session = {
            "session_id": session_id,
            "user_id": user_id,
            "request": {
                "natural_language": request.natural_language,
                "destination": request.destination,
                "duration_days": request.duration_days,
                "travelers": request.travelers,
                "preferences": request.preferences.dict() if hasattr(request.preferences, 'dict') else request.preferences
            },
            "status": "initiated",
            "created_at": datetime.now().isoformat(),
            "updated_at": datetime.now().isoformat(),
            "itinerary": None,
            "booking": None,
            "agent_logs": []
        }

        self._sessions[session_id] = session
        self._initialize_agent_logs(session_id)

        return session

    def get_session(self, session_id: str) -> Optional[Dict[str, Any]]:
        """Retrieve a session by ID"""
        return self._sessions.get(session_id)

    def update_session(
        self,
        session_id: str,
        data: Dict[str, Any]
    ) -> Optional[Dict[str, Any]]:
        """Update session data"""
        if session_id not in self._sessions:
            return None

        session = self._sessions[session_id]
        session.update(data)
        session["updated_at"] = datetime.now().isoformat()

        return session

    def delete_session(self, session_id: str) -> bool:
        """Delete a session"""
        if session_id in self._sessions:
            del self._sessions[session_id]
            if session_id in self._agent_logs:
                del self._agent_logs[session_id]
            return True
        return False

    def get_user_sessions(self, user_id: str) -> List[Dict[str, Any]]:
        """Get all sessions for a user"""
        return [
            session for session in self._sessions.values()
            if session["user_id"] == user_id
        ]

    def save_user_preferences(
        self,
        user_id: str,
        preferences: Dict[str, Any]
    ) -> Dict[str, Any]:
        """Save user preferences"""
        if user_id not in self._user_preferences:
            self._user_preferences[user_id] = {
                "user_id": user_id,
                "created_at": datetime.now().isoformat(),
                "preferences": {}
            }

        self._user_preferences[user_id]["preferences"].update(preferences)
        self._user_preferences[user_id]["updated_at"] = datetime.now().isoformat()

        return self._user_preferences[user_id]

    def get_user_preferences(self, user_id: str) -> Dict[str, Any]:
        """Get user preferences"""
        return self._user_preferences.get(user_id, {}).get("preferences", {})

    def log_agent_action(
        self,
        session_id: str,
        agent_name: str,
        action: str,
        details: Dict[str, Any]
    ):
        """Log an agent action for debugging and audit"""
        if session_id not in self._agent_logs:
            self._initialize_agent_logs(session_id)

        log_entry = {
            "timestamp": datetime.now().isoformat(),
            "agent": agent_name,
            "action": action,
            "details": details
        }

        self._agent_logs[session_id].append(log_entry)

        # Also add to session
        if session_id in self._sessions:
            self._sessions[session_id]["agent_logs"].append(log_entry)

    def get_agent_logs(self, session_id: str) -> List[Dict[str, Any]]:
        """Get agent logs for a session"""
        return self._agent_logs.get(session_id, [])

    def _initialize_agent_logs(self, session_id: str):
        """Initialize agent logs for a session"""
        self._agent_logs[session_id] = []

    def get_session_state(self, session_id: str) -> str:
        """Get current booking state for a session"""
        session = self.get_session(session_id)
        if not session:
            return "not_found"
        return session.get("status", "unknown")

    def update_booking_state(
        self,
        session_id: str,
        state: str,
        booking_data: Optional[Dict[str, Any]] = None
    ):
        """Update the booking state"""
        if session_id in self._sessions:
            self._sessions[session_id]["status"] = state
            if booking_data:
                self._sessions[session_id]["booking"] = booking_data
            self._sessions[session_id]["updated_at"] = datetime.now().isoformat()

    def clear_expired_sessions(self, max_age_hours: int = 24):
        """Clear sessions older than max_age_hours"""
        now = datetime.now()
        expired = []

        for session_id, session in self._sessions.items():
            created = datetime.fromisoformat(session["created_at"])
            age = (now - created).total_seconds() / 3600
            if age > max_age_hours:
                expired.append(session_id)

        for session_id in expired:
            self.delete_session(session_id)

        return len(expired)

    def to_json(self, session_id: str) -> str:
        """Export session as JSON string"""
        session = self.get_session(session_id)
        if session:
            return json.dumps(session, indent=2)
        return "{}"
