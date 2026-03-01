from engine.dispatcher import Dispatcher
from engine.events import Event


class RecordingEvent:
    def __init__(self, name: str, sink: list[str]) -> None:
        self.name = name
        self.sink = sink

    def handle(self) -> None:
        self.sink.append(self.name)


def test_dispatch_requires_started_dispatcher() -> None:
    dispatcher = Dispatcher(num_workers=1)

    try:
        dispatcher.dispatch(Event("should-fail"))
        assert False, "dispatch() should raise before start()"
    except RuntimeError:
        pass


def test_priority_queue_respects_priority_order_with_single_worker() -> None:
    handled: list[str] = []
    dispatcher = Dispatcher(num_workers=1, use_priority=True)
    dispatcher.start()

    dispatcher.dispatch(RecordingEvent("low", handled), priority=10)
    dispatcher.dispatch(RecordingEvent("high", handled), priority=0)
    dispatcher.dispatch(RecordingEvent("mid", handled), priority=5)

    completed = dispatcher.stop(timeout=1.0)

    assert completed is True
    assert handled == ["high", "mid", "low"]


def test_wait_all_timeout_returns_false_when_work_cannot_progress() -> None:
    dispatcher = Dispatcher(num_workers=0)
    dispatcher.start()
    dispatcher.dispatch(Event("stuck"))

    assert dispatcher.wait_all(timeout=0.05) is False
    assert dispatcher.stop(timeout=0.05) is False
