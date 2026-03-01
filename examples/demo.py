from __future__ import annotations

from engine.dispatcher import Dispatcher
from engine.events import Event
from engine.logger import configure_logger


def main() -> None:
    configure_logger()

    # use_priority=True για priority queue
    dispatcher = Dispatcher(num_workers=3, use_priority=True)
    dispatcher.start()

    try:
        # priority: smaller number = higher priority
        dispatcher.dispatch(Event("demo-event-low"), priority=10)
        dispatcher.dispatch(Event("demo-event-high"), priority=0)
        dispatcher.dispatch(Event("demo-event-mid"), priority=5)

        # timeout-safe wait/stop: π.χ. 2.0s
        completed = dispatcher.stop(timeout=2.0)
        if not completed:
            # αν θες να το “σκληρύνεις”:
            dispatcher.stop(force=True)
    except KeyboardInterrupt:
        # Graceful interrupt handling
        dispatcher.stop(force=True)


if __name__ == "__main__":
    main()