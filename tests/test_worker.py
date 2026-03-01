from queue import Queue
from threading import Event as ThreadEvent

from engine.worker import Worker


class RecordingEvent:
    def __init__(self, sink: list[str], value: str) -> None:
        self.sink = sink
        self.value = value

    def handle(self) -> None:
        self.sink.append(self.value)


def test_worker_handles_tuple_payload_and_stops_with_sentinel() -> None:
    queue: Queue[object] = Queue()
    stop_event = ThreadEvent()
    sink: list[str] = []

    worker = Worker(queue, stop_event)
    worker.start()

    queue.put((0, 1, RecordingEvent(sink, "ok")))
    queue.put(None)
    worker.join(timeout=1.0)

    assert worker.is_alive() is False
    assert sink == ["ok"]


def test_worker_exits_when_stop_event_is_set() -> None:
    queue: Queue[object] = Queue()
    stop_event = ThreadEvent()
    worker = Worker(queue, stop_event)

    stop_event.set()
    worker.start()
    worker.join(timeout=1.0)

    assert worker.is_alive() is False
