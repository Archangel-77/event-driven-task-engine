[![Python](https://img.shields.io/badge/python-3.8%2B-blue)]()
[![License](https://img.shields.io/badge/license-MIT-green)]()
[![Build](https://github.com/Archangel-77/event-driven-task-engine/actions/workflows/python-app.yml/badge.svg)]()

# Event-Driven Task Engine (Python)

A lightweight, modular event-driven task processing engine built in Python.

This project demonstrates event-driven design, thread-based concurrency, queue-backed coordination, and clean component boundaries in a compact codebase.

## Architecture

```text
                    +------------------+
                    |  Client / Demo   |
                    +------------------+
                              |
                              | dispatch(event, priority?)
                              v
                    +------------------+
                    |    Dispatcher    |
                    | start/stop/wait  |
                    +------------------+
                              |
                 +------------+------------+
                 |                         |
                 v                         v
         +---------------+         +----------------+
         | Queue         |         | PriorityQueue  |
         | FIFO mode     |         | priority mode  |
         +---------------+         +----------------+
                 \                         /
                  \                       /
                   v                     v
                  +-----------------------+
                  |      Worker Threads   |
                  |   event.handle()      |
                  +-----------------------+
```

## Core Components

- `Dispatcher`
- `Worker`
- `Event`
- `Logger`

## Concurrency Guarantees

- `dispatch()` is rejected before `start()` with a `RuntimeError`.
- In priority mode, events are enqueued as `(priority, sequence, event)` tuples.
- Lower numeric priority runs first (`0` before `5` before `10`).
- Sequence IDs preserve insertion order for equal priorities.
- `wait_all(timeout=...)` returns `False` if tasks are still unfinished after timeout.
- `stop(timeout=...)` waits for completion, then performs graceful worker shutdown.
- In priority mode, shutdown uses priority-safe sentinel tuples (no heap type errors).
- Worker shutdown is deterministic: one sentinel per worker, then `join()`.

## Running

From repository root:

```bash
python -m main
python -m examples.demo
```

## Testing

```bash
python -m pytest -q
```

Coverage is enforced in CI with a minimum threshold of `85%` for the `engine` package.

## Quality Gates

- Linting: `ruff check .`
- Type checking: `mypy`
- Tests + coverage: `pytest -q` (configured via `pyproject.toml`)
- CI workflow: `.github/workflows/python-app.yml` on push and pull request

## Local Dev Setup

```bash
python -m pip install -e .[dev]
ruff check .
mypy --explicit-package-bases engine main.py examples/demo.py
pytest -q
```

## Project Structure

```text
event-driven-task-engine/
├── engine/
│   ├── dispatcher.py
│   ├── worker.py
│   ├── events.py
│   └── logger.py
├── examples/
│   └── demo.py
├── tests/
│   ├── test_dispatcher.py
│   └── test_events.py
├── main.py
├── pyproject.toml
└── README.md
```

## Why This Is Portfolio-Relevant

- Demonstrates practical concurrency control with explicit lifecycle management.
- Shows clean separations between orchestration, execution, and event behavior.
- Includes targeted tests that verify behavior and failure modes, not just happy paths.
- Keeps implementation minimal while preserving production-style operational semantics.
