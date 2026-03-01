from __future__ import annotations

import time
from itertools import count
from queue import PriorityQueue, Queue
from threading import Event as ThreadEvent
from typing import Any, Optional, Union

from engine.logger import get_logger
from engine.worker import Worker

logger = get_logger(__name__)

QueueType = Union[Queue[object], PriorityQueue[Any]]
_SENTINEL_PRIORITY = float("inf")
_SENTINEL_COUNTER = count()


class Dispatcher:
    def __init__(self, num_workers: int = 2, use_priority: bool = False) -> None:
        self.queue: QueueType = PriorityQueue() if use_priority else Queue()
        self.use_priority = use_priority
        self.stop_event = ThreadEvent()
        self._seq = 0
        self.workers = [Worker(self.queue, self.stop_event) for _ in range(num_workers)]
        self._started = False

    def start(self) -> None:
        if self._started:
            return
        logger.info("Starting dispatcher")
        for w in self.workers:
            w.start()
        self._started = True

    def dispatch(self, event: object, *, priority: int = 0) -> None:
        if not self._started:
            raise RuntimeError("Dispatcher is not started. Call start() first.")

        if self.use_priority:
            # PriorityQueue orders by (priority, seq, event)
            self._seq += 1
            self.queue.put((priority, self._seq, event))
        else:
            self.queue.put(event)

    def wait_all(self, timeout: Optional[float] = None) -> bool:
        """
        Wait until all tasks are completed.
        Returns True if completed, False if timed out.
        """
        if timeout is None:
            self.queue.join()
            return True

        deadline = time.monotonic() + timeout
        while time.monotonic() < deadline:
            if getattr(self.queue, "unfinished_tasks", 0) == 0:
                return True
            time.sleep(0.05)
        return getattr(self.queue, "unfinished_tasks", 0) == 0

    def stop(self, *, timeout: Optional[float] = None, force: bool = False) -> bool:
        """
        Clean shutdown:
        - waits for tasks (with optional timeout)
        - sends sentinels
        - joins workers

        If force=True, skips waiting for tasks and asks workers to exit.
        Returns True if tasks completed (or force=True), False if timed out before completion.
        """
        if not self._started:
            return True

        completed = True

        if force:
            logger.info("Force stopping dispatcher (skipping task wait)")
            self.stop_event.set()
        else:
            logger.info("Waiting for all tasks to complete")
            completed = self.wait_all(timeout=timeout)

        logger.info("Stopping dispatcher")

        # Send sentinel per worker so get() can unblock (even without stop_event)
        for _ in self.workers:
            if self.use_priority:
                # Keep heap item shape stable in priority mode.
                self.queue.put((_SENTINEL_PRIORITY, next(_SENTINEL_COUNTER), None))
            else:
                self.queue.put(None)

        for w in self.workers:
            w.join()

        logger.info("All workers stopped")
        self._started = False
        return True if force else completed
