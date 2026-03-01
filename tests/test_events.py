from engine.events import Event


def test_event_handle_logs_event_name(caplog) -> None:
    with caplog.at_level("INFO"):
        Event("test").handle()

    assert "Handling event: test" in caplog.text
