from queue import Queue
from threading import Thread
from .worker import Worker

class Dispatcher:
    def __init__(self, num_workers=2):
        self.queue = Queue()
        self.workers = [Worker(self.queue) for _ in range(num_workers)]

    def start(self):
        for worker in self.workers:
            worker.start()

    def dispatch(self, event):
        self.queue.put(event)

    def stop(self):
        for _ in self.workers:
            self.queue.put(None)