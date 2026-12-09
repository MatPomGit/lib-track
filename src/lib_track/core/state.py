"""Immutable snapshots emitted by the point tracker."""
from dataclasses import dataclass
from typing import Literal

from .observation import TrackObservation


@dataclass(frozen=True, slots=True)
class TrackState:
    """Session-local identity and last measured point (never a prediction)."""

    track_id: int
    timestamp_monotonic_s: float
    last_observation: TrackObservation
    missed_frames: int
    status: Literal["active", "lost", "terminated"]

    @property
    def position_px(self) -> tuple[float, float]:
        return self.last_observation.geometry_px
