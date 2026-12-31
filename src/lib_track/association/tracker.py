"""Deterministic, single-stream greedy point association in pixel space."""
from math import dist

from ..core.observation import TrackObservation, _finite_real
from ..core.state import TrackState
from ..motion.constant_velocity import predict_position


class PointTracker2D:
    """One tracker per stream, clock domain and coordinate frame."""

    def __init__(
        self, *, stream_id: str, clock_domain: str, frame_id: str,
        max_distance_px: float, max_missed_frames: int = 2,
        use_motion_prediction: bool = False,
    ) -> None:
        for value in (stream_id, clock_domain, frame_id):
            if not isinstance(value, str) or not value.strip():
                raise ValueError("scope identifiers must be nonempty strings")
        if not _finite_real(max_distance_px) or max_distance_px <= 0:
            raise ValueError("max_distance_px must be finite and positive")
        if type(max_missed_frames) is not int or max_missed_frames < 0:
            raise ValueError("max_missed_frames must be a nonnegative integer")
        if type(use_motion_prediction) is not bool:
            raise ValueError("use_motion_prediction must be a bool")
        self._use_motion_prediction = use_motion_prediction
        self._previous: dict[int, TrackObservation] = {}
        self._scope = (stream_id, clock_domain, frame_id)
        self._gate = float(max_distance_px)
        self._max_missed = max_missed_frames
        self._last_time = None
        self._next_id = 1
        self._tracks: dict[int, TrackState] = {}

    @property
    def tracks(self) -> tuple[TrackState, ...]:
        """Current active/lost tracks, in ID order."""
        return tuple(self._tracks[k] for k in sorted(self._tracks))

    def update(
        self, timestamp_monotonic_s: float,
        observations: list[TrackObservation] | tuple[TrackObservation, ...],
    ) -> tuple[TrackState, ...]:
        """Process one frame atomically; include newly terminated tracks once."""
        if not _finite_real(timestamp_monotonic_s):
            raise ValueError("INVALID_TIMESTAMP")
        if self._last_time is not None and timestamp_monotonic_s <= self._last_time:
            raise ValueError("OUT_OF_ORDER")
        if not isinstance(observations, (list, tuple)):
            raise ValueError("UNSUPPORTED_OBSERVATION")
        by_id: dict[str, TrackObservation] = {}
        for obs in observations:
            if not isinstance(obs, TrackObservation):
                raise ValueError("UNSUPPORTED_OBSERVATION")
            stream, clock, frame = self._scope
            if obs.clock_domain != clock:
                raise ValueError("TIMEBASE_MISMATCH")
            if obs.frame_id != frame:
                raise ValueError("FRAME_MISMATCH")
            if obs.stream_id != stream:
                raise ValueError("STREAM_MISMATCH")
            if obs.timestamp_monotonic_s != timestamp_monotonic_s:
                raise ValueError("TIMESTAMP_MISMATCH")
            if obs.observation_id in by_id:
                raise ValueError("DUPLICATE_OBSERVATION")
            by_id[obs.observation_id] = obs

        # A total order makes ties independent of the input order.
        candidates = []
        for track in self._tracks.values():
            position = track.position_px
            if self._use_motion_prediction and track.track_id in self._previous:
                position = predict_position(self._previous[track.track_id],
                                            track.last_observation, timestamp_monotonic_s)
            for obs_id, obs in by_id.items():
                distance = dist(position, obs.geometry_px)
                if distance <= self._gate:
                    candidates.append((distance, track.track_id, obs_id))
        matched: dict[int, str] = {}
        used: set[str] = set()
        for _, track_id, obs_id in sorted(candidates):
            if track_id not in matched and obs_id not in used:
                matched[track_id] = obs_id
                used.add(obs_id)

        states: dict[int, TrackState] = {}
        for track_id, old in self._tracks.items():
            if track_id in matched:
                states[track_id] = TrackState(
                    track_id, timestamp_monotonic_s, by_id[matched[track_id]], 0, "active"
                )
            else:
                missed = old.missed_frames + 1
                status = "terminated" if missed > self._max_missed else "lost"
                states[track_id] = TrackState(
                    track_id, timestamp_monotonic_s, old.last_observation, missed, status
                )

        next_id = self._next_id
        for obs_id in sorted(by_id.keys() - used):
            states[next_id] = TrackState(
                next_id, timestamp_monotonic_s, by_id[obs_id], 0, "active"
            )
            next_id += 1

        previous = dict(self._previous)
        if self._use_motion_prediction:
            for track_id in matched:
                previous[track_id] = self._tracks[track_id].last_observation
        self._previous = {k: v for k, v in previous.items() if states[k].status != "terminated"}
        self._tracks = {k: v for k, v in states.items() if v.status != "terminated"}
        self._next_id = next_id
        self._last_time = timestamp_monotonic_s
        return tuple(states[k] for k in sorted(states))
