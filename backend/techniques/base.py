from abc import ABC, abstractmethod
from typing import Dict, Any, Optional

class RedTeamTechnique(ABC):
    """
    Abstract base class for all Red Team techniques.
    """
    
    @property
    @abstractmethod
    def id(self) -> str:
        """Unique identifier for the technique (e.g., 'load_bearing_assumptions')."""
        pass

    @property
    @abstractmethod
    def name(self) -> str:
        """Human-readable name of the technique."""
        pass

    @property
    @abstractmethod
    def description(self) -> str:
        """Brief description of what the technique does."""
        pass

    @property
    @abstractmethod
    def category(self) -> str:
        """Category of the technique (e.g., 'Assumption Attacks')."""
        pass

    @abstractmethod
    def get_prompt(self, thesis: str, context: str, **kwargs) -> str:
        """
        Generates the specific prompt for this technique.
        """
        pass

class TechniqueRegistry:
    _registry: Dict[str, RedTeamTechnique] = {}

    @classmethod
    def register(cls, technique: RedTeamTechnique):
        cls._registry[technique.id] = technique

    @classmethod
    def get(cls, technique_id: str) -> Optional[RedTeamTechnique]:
        return cls._registry.get(technique_id)

    @classmethod
    def get_all(cls) -> Dict[str, RedTeamTechnique]:
        return cls._registry
