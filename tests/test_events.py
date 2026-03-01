from engine.events import Event

def test_event_handle(capsys):
    e = Event("test")
    e.handle()
    captured = capsys.readouterr()
    assert "Handling event" in captured.out