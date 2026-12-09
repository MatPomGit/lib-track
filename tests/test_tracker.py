"""Synthetic ground-truth and contract tests; no real participant data."""
import sys
import unittest
from dataclasses import FrozenInstanceError
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "src"))
from lib_track.association.tracker import PointTracker2D
from lib_track.core.observation import TrackObservation


def obs(t, x, name="a", y=0, **changes):
    values = dict(observation_id=name, stream_id="cam", timestamp_monotonic_s=t,
                  clock_domain="clock", frame_id="image", geometry_px=(x, y))
    values.update(changes)
    return TrackObservation(**values)


def tracker(**changes):
    values = dict(stream_id="cam", clock_domain="clock", frame_id="image",
                  max_distance_px=5, max_missed_frames=2)
    values.update(changes)
    return PointTracker2D(**values)


class TrackerTests(unittest.TestCase):
    def test_linear_ground_truth_and_irregular_time(self):
        tr = tracker()
        for t, x in [(0, 0), (0.25, 1), (2, 4), (3, 5)]:
            (state,) = tr.update(t, [obs(t, x)])
            self.assertEqual((state.track_id, state.position_px, state.status),
                             (1, (x, 0), "active"))
            self.assertEqual(state.last_observation.timestamp_monotonic_s, t)
        with self.assertRaises(FrozenInstanceError):
            state.track_id = 9

    def test_two_separated_objects(self):
        tr = tracker()
        for t in range(4):
            states = tr.update(t, [obs(t, 20-t, "b"), obs(t, t, "a")])
            self.assertEqual([(s.track_id, s.position_px) for s in states],
                             [(1, (t, 0)), (2, (20-t, 0))])

    def test_loss_reacquisition_and_termination(self):
        tr = tracker()
        tr.update(0, [obs(0, 1)])
        (lost,) = tr.update(1, [])
        self.assertEqual((lost.status, lost.missed_frames, lost.timestamp_monotonic_s),
                         ("lost", 1, 1))
        self.assertEqual(lost.last_observation.timestamp_monotonic_s, 0)
        self.assertEqual(tr.update(2, [obs(2, 3)])[0].track_id, 1)
        self.assertEqual(tr.update(3, [])[0].status, "lost")
        self.assertEqual(tr.update(4, [])[0].status, "lost")
        self.assertEqual(tr.update(5, [])[0].status, "terminated")
        self.assertEqual(tr.tracks, ())
        self.assertEqual(tr.update(6, []), ())
        self.assertEqual(tr.update(7, [obs(7, 3)])[0].track_id, 2)

    def test_gate_inclusive_and_unmatched(self):
        tr = tracker(max_missed_frames=0)
        tr.update(0, [obs(0, 0)])
        self.assertEqual(tr.update(1, [obs(1, 5)])[0].track_id, 1)
        states = tr.update(2, [obs(2, 11)])
        self.assertEqual([(s.track_id, s.status) for s in states],
                         [(1, "terminated"), (2, "active")])

    def test_ties_and_one_to_one(self):
        a, b = tracker(), tracker()
        for tr in (a, b):
            tr.update(0, [obs(0, -1, "a"), obs(0, 1, "b")])
        frame = [obs(1, 0, "d"), obs(1, 0, "c")]
        left, right = a.update(1, frame), b.update(1, frame[::-1])
        self.assertEqual(left, right)
        self.assertEqual([s.last_observation.observation_id for s in left], ["c", "d"])
        self.assertEqual(len({s.track_id for s in left}), 2)

    def test_one_observation_cannot_update_two_tracks(self):
        tr = tracker()
        tr.update(0, [obs(0, -1, "a"), obs(0, 1, "b")])
        states = tr.update(1, [obs(1, 0)])
        self.assertEqual([s.status for s in states], ["active", "lost"])

    def test_crossing_exposes_baseline_identity_switch(self):
        tr = tracker()
        tr.update(0, [obs(0, -2, "a"), obs(0, 2, "b")])
        states = tr.update(1, [obs(1, 1, "a"), obs(1, -1, "b")])
        # Synthetic labels represent true identities; nearest position swaps them.
        self.assertEqual([s.last_observation.observation_id for s in states], ["b", "a"])

    def test_scope_and_order_rejection_is_atomic(self):
        tr = tracker()
        tr.update(0, [obs(0, 0)])
        before = tr.tracks
        for code, t, frame in [
            ("TIMEBASE_MISMATCH", 1, [obs(1, 1, clock_domain="other")]),
            ("FRAME_MISMATCH", 1, [obs(1, 1, frame_id="other")]),
            ("STREAM_MISMATCH", 1, [obs(1, 1, stream_id="other")]),
            ("TIMESTAMP_MISMATCH", 1, [obs(2, 1)]),
            ("DUPLICATE_OBSERVATION", 1, [obs(1, 1), obs(1, 2)]),
            ("UNSUPPORTED_OBSERVATION", 1, [object()]),
            ("OUT_OF_ORDER", 0, []),
            ("OUT_OF_ORDER", -1, []),
            ("INVALID_TIMESTAMP", float("nan"), []),
        ]:
            with self.subTest(code=code), self.assertRaisesRegex(ValueError, code):
                tr.update(t, frame)
            self.assertEqual(tr.tracks, before)
        self.assertEqual(tr.update(1, [obs(1, 1)])[0].track_id, 1)

    def test_invalid_configuration_and_extreme_positions(self):
        for changes in ({"max_distance_px": True}, {"max_distance_px": 0},
                        {"max_distance_px": float("inf")}, {"max_missed_frames": -1},
                        {"max_missed_frames": True}, {"stream_id": " "}):
            with self.subTest(changes=changes), self.assertRaises(ValueError):
                tracker(**changes)
        tr = tracker()
        tr.update(0, [obs(0, -1e308)])
        states = tr.update(1, [obs(1, 1e308)])
        self.assertEqual([s.status for s in states], ["lost", "active"])

    def test_empty_frames_and_session_local_ids(self):
        tr = tracker()
        self.assertEqual(tr.update(0, []), ())
        self.assertEqual(tr.update(1, [obs(1, 0)])[0].track_id, 1)
        self.assertEqual(tracker().update(0, [obs(0, 0)])[0].track_id, 1)


if __name__ == "__main__":
    unittest.main()
