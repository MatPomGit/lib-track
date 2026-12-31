"""Constant-velocity extrapolation in pixel space, without covariance."""
from ..core.observation import TrackObservation, _finite_real


def predict_position(
    previous: TrackObservation,
    latest: TrackObservation,
    timestamp_monotonic_s: float,
) -> tuple[float, float]:
    """Extrapolate from two measured points; fall back on numerical overflow."""
    if not isinstance(previous, TrackObservation) or not isinstance(latest, TrackObservation):
        raise ValueError("UNSUPPORTED_OBSERVATION")
    if (previous.stream_id, previous.clock_domain, previous.frame_id) != (
        latest.stream_id, latest.clock_domain, latest.frame_id
    ):
        raise ValueError("SCOPE_MISMATCH")
    if not _finite_real(timestamp_monotonic_s):
        raise ValueError("INVALID_TIMESTAMP")
    if not previous.timestamp_monotonic_s < latest.timestamp_monotonic_s <= timestamp_monotonic_s:
        raise ValueError("OUT_OF_ORDER")
    dt = float(latest.timestamp_monotonic_s) - float(previous.timestamp_monotonic_s)
    horizon = float(timestamp_monotonic_s) - float(latest.timestamp_monotonic_s)
    if not _finite_real(dt) or dt <= 0 or not _finite_real(horizon):
        return latest.geometry_px
    ratio = horizon / dt
    if not _finite_real(ratio):
        return latest.geometry_px
    point = tuple(float(b) + (float(b) - float(a)) * ratio
                  for a, b in zip(previous.geometry_px, latest.geometry_px))
    if not all(_finite_real(v) for v in point):
        return latest.geometry_px
    return point[0], point[1]
