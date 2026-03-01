from __future__ import annotations

from dataclasses import dataclass
from typing import Protocol

from engine.logger import get_logger

logger = get_logger(__name__)


class Handleable(Protocol):
    def handle(self) -> None: ...


@dataclass(frozen=True)
class Event:
    name: str

    def handle(self) -> None:
        logger.info("Handling event: %s", self.name)