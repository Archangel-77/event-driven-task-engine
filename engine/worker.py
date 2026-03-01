from __future__ import annotations

from queue import Empty
from threading import Event as ThreadEvent
from threading import Thread
from typing import Protocol

from engine.logger import get_logger

logger = get_logger(__name__)


class TaskQueue(Protocol):
    def get(self, block: bool = True, timeout: float | None = None) -> object: ...
    def task_done(self) -> None: ...


class Worker(Thread):
    def __init__(self, queue: TaskQueue, stop_event: ThreadEvent) -> None:
        super().__init__()
        self.queue = queue
        self.stop_event = stop_event

    def run(self) -> None:
        logger.info("Worker started")

        while True:
            if self.stop_event.is_set():
                logger.info("Worker stop event set; exiting")
                break

            try:
                item = self.queue.get(timeout=0.2)
            except Empty:
                continue

            try:
                # Sentinel shutdown
                if item is None:
                    logger.info("Worker shutting down")
                    break

                # PriorityQueue items are (priority, seq, event)
                if isinstance(item, tuple) and len(item) == 3:
                    _, _, event = item
                else:
                    event = item

                if event is None:
                    logger.info("Worker shutting down")
                    break

                # Event must have handle()
                event.handle()  # type: ignore[attr-defined]
            except Exception:
                logger.exception("Error while handling event")
            finally:
                self.queue.task_done()

        logger.info("Worker exited cleanly")
