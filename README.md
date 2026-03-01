[![Python](https://img.shields.io/badge/python-3.8%2B-blue)]()
[![License](https://img.shields.io/badge/license-MIT-green)]()
[![Build](https://github.com/Archangel-77/event-driven-task-engine/actions/workflows/python-app.yml/badge.svg)]()

# Event-Driven Task Engine (Python)

A lightweight, modular event-driven task processing engine built in Python.

This repository demonstrates clean architecture principles, thread-based concurrency, queue-driven message passing, and structured runtime behavior. It is intentionally minimal, but designed to reflect production-style backend engineering decisions.

---

## Project Purpose

This project serves as a focused demonstration of:

- Event-driven system design
- Thread-based concurrency in Python
- Message queue coordination
- Separation of concerns
- Clean project structure
- Maintainable and extensible architecture

It is not a framework, but an architectural example.

---

## High-Level Architecture

The engine follows a simple message-driven processing model:

Client Code  
→ Dispatcher  
→ Thread-safe Queue  
→ Worker Threads  
→ Event Handlers  
+-------------+
|   Client    |
+-------------+
         |
         v
+----------------+
|  Dispatcher    |
+----------------+
         |
         v
+----------------+
| Thread-Safe Q  |
+----------------+
   |     |     |
   v     v     v
Worker1 Worker2 WorkerN

### Core Components

- **Dispatcher**
  - Owns the central queue
  - Manages worker lifecycle
  - Accepts and routes events

- **Worker**
  - Runs in its own thread
  - Consumes events from the queue
  - Executes event logic safely

- **Event**
  - Encapsulates executable task logic
  - Defines its own `handle()` method

- **Logger**
  - Provides structured runtime visibility
  - Assists in debugging and tracing

---

## Concurrency Model

The engine uses:

- `threading.Thread`
- `queue.Queue` (thread-safe)
- Sentinel-based graceful shutdown

Design goals:

- Avoid shared mutable state
- Prefer message passing over direct coupling
- Keep execution units isolated
- Ensure deterministic shutdown behavior

Workers are daemonized and consume events until receiving a termination signal.

---

## Project Structure
event-driven-task-engine/
│
├── engine/
│ ├── dispatcher.py
│ ├── worker.py
│ ├── events.py
│ └── logger.py
│
├── examples/
│ └── demo.py
│
├── tests/
│ └── test_dispatcher.py
│
├── main.py
├── requirements.txt
└── README.md

---

## Running the Example

```bash
python main.py

Example Output:
Handling event: event-1
Handling event: event-2
Handling event: event-3
Design Decisions
1. Queue-Based Communication

A thread-safe queue allows safe communication between producer (dispatcher) and consumers (workers).

2. Explicit Lifecycle Control

The dispatcher explicitly starts and stops workers using sentinel values for clean shutdown.

3. Encapsulated Event Logic

Events own their behavior, promoting extensibility and reducing dispatcher complexity.

4. Minimal Shared State

The design avoids shared mutable global state to reduce concurrency bugs.

Observability & Debugging

Although minimal, the structure supports:

Structured logging integration

Execution tracing

Runtime diagnostics

Profiling hooks

The architecture is intentionally observability-friendly.

Testing

Basic unit tests validate dispatcher behavior and worker execution flow.

Run tests using:

pytest
Possible Extensions

This minimal engine can be extended with:

Asyncio-based implementation

Priority queues

Retry and backoff strategies

Metrics collection

Structured JSON logging

Distributed broker integration (e.g., Redis, RabbitMQ)

Horizontal scaling

Engineering Focus

This repository emphasizes:

Architectural clarity over size

Readability over abstraction complexity

Concurrency correctness

Maintainability

Explicit system reasoning

It reflects a backend engineering mindset applied to a focused example system.

Author

Panagiotis Panageas
BSc Computer Science (In Progress)