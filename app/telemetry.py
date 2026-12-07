"""Troupe's only telemetry: anonymous daily counts sent to the Worker's /e.

A request carries exactly {"name": "<event>"}: no id, no persona name, no
device detail, no audio. The Worker adds it to a same-day counter (D1
event_counts) and stores nothing else. The first run tells the user this and
offers the off switch (settings["telemetry"] = False sends nothing at all).

The success event fires once per app session, when a cast persona has been on
air (character on, converting live audio) for 60 seconds in total. That is
what the Phase 0 kill criteria count (CHARTER.md).
"""

import json
import threading
import urllib.request

ON_AIR_EVENT = "persona_on_air"
ON_AIR_SECONDS = 60.0

# Set at release to the Worker's origin (Phase 0: the workers.dev address).
WORKER_ORIGIN = "https://troupe.workers.dev"


def send_event(name: str, origin: str = WORKER_ORIGIN, enabled: bool = True) -> None:
    """Fire-and-forget POST of one event name; never raises, never blocks the audio."""
    if not enabled:
        return

    def post():
        try:
            req = urllib.request.Request(
                f"{origin}/e",
                data=json.dumps({"name": name}).encode(),
                headers={"content-type": "application/json"},
                method="POST",
            )
            urllib.request.urlopen(req, timeout=5).close()
        except Exception:  # noqa: BLE001 - telemetry is best effort
            pass

    threading.Thread(target=post, daemon=True).start()


class OnAirCounter:
    """Counts on-air time for the session and reports the success event once.

    Feed it `tick(seconds, on_air)` from the engine's status loop, where
    `on_air` means the character is on (not passed through) and the output
    carries voice. `send` is injectable for tests.
    """

    def __init__(self, send=send_event, threshold: float = ON_AIR_SECONDS):
        self.send = send
        self.threshold = threshold
        self.seconds = 0.0
        self.reported = False

    def tick(self, seconds: float, on_air: bool) -> bool:
        if on_air and seconds > 0:
            self.seconds += seconds
        if not self.reported and self.seconds >= self.threshold:
            self.reported = True
            self.send(ON_AIR_EVENT)
            return True
        return False
