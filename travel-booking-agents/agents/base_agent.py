"""
Base Agent Class

Provides the foundation for all booking agents.
"""

from abc import ABC, abstractmethod
from typing import Dict, Any
import asyncio
import random


class BaseAgent(ABC):
    """
    Abstract base class for all booking agents.
    """
    
    def __init__(self, agent_name: str):
        self.agent_name = agent_name
        self.status = "initialized"
    
    @abstractmethod
    async def book(self, trip_params: Dict[str, Any]) -> Dict[str, Any]:
        """
        Abstract method to be implemented by each agent.
        
        Args:
            trip_params: Dictionary containing trip parameters
            
        Returns:
            Dictionary containing booking results
        """
        pass
    
    async def _simulate_api_call(self, delay: float = None) -> None:
        """
        Simulates an API call with random delay.
        
        Args:
            delay: Optional fixed delay in seconds
        """
        if delay is None:
            delay = random.uniform(1.0, 3.0)
        await asyncio.sleep(delay)
    
    def _log(self, message: str) -> None:
        """
        Logs a message with agent name prefix.
        
        Args:
            message: Message to log
        """
        print(f"[{self.agent_name}] {message}")
