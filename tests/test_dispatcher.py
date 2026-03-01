from engine.dispatcher import Dispatcher
from engine.events import Event

def test_dispatch():
    dispatcher = Dispatcher(num_workers=1)
    dispatcher.start()
    dispatcher.dispatch(Event("test"))
    dispatcher.stop()