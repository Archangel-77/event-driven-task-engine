class Event:
    def __init__(self, name):
        self.name = name

    def handle(self):
        print(f"Handling event: {self.name}")