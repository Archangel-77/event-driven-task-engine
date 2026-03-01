from engine.dispatcher import Dispatcher
from engine.events import Event
import time

dispatcher = Dispatcher(num_workers=3)
dispatcher.start()

for i in range(5):
    dispatcher.dispatch(Event(f"event-{i}"))

time.sleep(1)
dispatcher.stop()