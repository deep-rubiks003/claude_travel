"""
Base Agent Class
Abstract base class for all Drift agents
"""

from abc import ABC, abstractmethod
from typing import Any, Dict, Optional
from datetime import datetime


class BaseAgent(ABC):
    """
    Abstract base class for all agents in the Drift platform.
    Each agent is responsible for a specific domain of travel planning.
    """

    def __init__(self, name: str, session_store=None):
        self.name = name
        self.session_store = session_store
        self.created_at = datetime.now()

    @abstractmethod
    async def execute(self, session_id: str, task_data: Dict[str, Any]) -> Dict[str, Any]:
        """
        Execute the agent's primary function.

        Args:
            session_id: Unique session identifier
            task_data: Data required for the agent's task

        Returns:
            Dictionary containing the agent's output
        """
        pass

    async def validate_input(self, task_data: Dict[str, Any]) -> bool:
        """Validate input data before execution"""
        return True

    def log_action(self, session_id: str, action: str, details: Dict[str, Any]):
        """Log agent actions to session store"""
        if self.session_store:
            self.session_store.log_agent_action(
                session_id=session_id,
                agent_name=self.name,
                action=action,
                details=details
            )

    async def rollback(self, session_id: str, task_data: Dict[str, Any]) -> bool:
        """
        Rollback agent actions if needed.
        Override in subclasses that require rollback capability.
        """
        return True
