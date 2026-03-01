from threading import Thread

class Worker(Thread):
    def __init__(self, queue):
        super().__init__()
        self.queue = queue
        self.daemon = True

    def run(self):
        while True:
            event = self.queue.get()
            if event is None:
                break
            event.handle()