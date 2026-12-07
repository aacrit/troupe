"""Run: python -m unittest discover -s app (stdlib only)."""

import unittest

from telemetry import ON_AIR_EVENT, OnAirCounter, send_event


class OnAirCounterTests(unittest.TestCase):
    def test_reports_once_after_sixty_seconds_on_air(self):
        sent = []
        c = OnAirCounter(send=sent.append)
        hits = [c.tick(1.0, True) for _ in range(90)]
        self.assertEqual(sent, [ON_AIR_EVENT])
        self.assertTrue(hits[59])
        self.assertEqual(sum(hits), 1)

    def test_time_off_air_does_not_count(self):
        sent = []
        c = OnAirCounter(send=sent.append)
        for _ in range(120):
            c.tick(1.0, False)
        for _ in range(59):
            c.tick(1.0, True)
        self.assertEqual(sent, [])

    def test_disabled_send_does_nothing(self):
        send_event("anything", origin="http://127.0.0.1:9", enabled=False)  # returns at once, no thread


if __name__ == "__main__":
    unittest.main()
