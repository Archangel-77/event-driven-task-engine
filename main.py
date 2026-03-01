import time

from engine.dispatcher import Dispatcher
from engine.events import Event
from engine.logger import configure_logger


def main() -> None:
    configure_logger()

    dispatcher = Dispatcher(num_workers=3)
    dispatcher.start()

    for i in range(5):
        dispatcher.dispatch(Event(f"demo-event-{i}"))

    time.sleep(1)
    dispatcher.stop()


if __name__ == "__main__":
    main()
