"""Abstract interfaces for song features."""

from abc import ABC, abstractmethod
from src.song import Song


class Recommendable(ABC):
    """Interface for objects that score song similarity."""

    @abstractmethod
    def similarity_score(self, other: Song) -> float:
        """This method calculates similarity to another song."""
        raise NotImplementedError


class Classifiable(ABC):
    """Interface for objects with a popularity classification."""

    @property
    @abstractmethod
    def popularity_level(self) -> str:
        """This method returns a streaming popularity category."""
        raise NotImplementedError