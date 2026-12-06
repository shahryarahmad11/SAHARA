"""Priority command multiplexer for SAHARA safety arbitration."""

from __future__ import annotations

from dataclasses import dataclass
from datetime import datetime, timezone
from enum import IntEnum
from typing import Callable, Dict, List, Optional
import time


class CommandSource(IntEnum):
    """Command sources ordered from highest (0) to lowest (3) priority."""

    ESTOP = 0
    MANUAL_JOYSTICK = 1
    MODE_FSM = 2
    AUTONOMOUS_NAV = 3


@dataclass(frozen=True)
class TwistCommand:
    """2D planar velocity command equivalent to geometry_msgs/Twist."""

    linear_x: float = 0.0
    angular_z: float = 0.0


@dataclass(frozen=True)
class CommandLogEntry:
    """Timestamped audit record of an arbitrated velocity decision."""

    timestamp_utc: str
    selected_source: str
    command: TwistCommand
    estop_latched: bool
    reason: str


@dataclass
class _SourceState:
    command: TwistCommand
    updated_at: float


class PriorityMultiplexer:
    """Deterministic priority multiplexer with stale-command expiry and E-stop latching.

    Priority order:
        ESTOP (0) > MANUAL_JOYSTICK (1) > MODE_FSM (2) > AUTONOMOUS_NAV (3)
    """

    def __init__(
        self,
        timeout_sec: float = 0.5,
        clock: Optional[Callable[[], float]] = None,
        max_log_entries: int = 1000,
    ) -> None:
        if timeout_sec <= 0:
            raise ValueError("timeout_sec must be positive")
        self.timeout_sec = timeout_sec
        self._clock = clock or time.monotonic
        self._max_log_entries = max_log_entries
        self._sources: Dict[CommandSource, _SourceState] = {}
        self._estop_latched: bool = False
        self._log: List[CommandLogEntry] = []

    @property
    def estop_latched(self) -> bool:
        """Return True if emergency stop is currently latched."""
        return self._estop_latched

    @property
    def log(self) -> List[CommandLogEntry]:
        """Return a copy of the timestamped arbitration audit log."""
        return list(self._log)

    def submit(self, source: CommandSource, command: TwistCommand) -> None:
        """Submit a velocity command from a given source."""
        now = self._clock()
        if source == CommandSource.ESTOP:
            self._estop_latched = True
            self._sources[source] = _SourceState(command=TwistCommand(0.0, 0.0), updated_at=now)
        else:
            self._sources[source] = _SourceState(command=command, updated_at=now)

    def reset_estop(self) -> None:
        """Clear a latched emergency stop and remove any cached ESTOP state."""
        self._estop_latched = False
        self._sources.pop(CommandSource.ESTOP, None)

    def select(self) -> TwistCommand:
        """Select the highest-priority active command and record a log entry."""
        now = self._clock()

        if self._estop_latched:
            cmd = TwistCommand(0.0, 0.0)
            self._record(CommandSource.ESTOP.name, cmd, "E-stop latched")
            return cmd

        for source in sorted(CommandSource):
            if source == CommandSource.ESTOP:
                continue
            state = self._sources.get(source)
            if state is None:
                continue
            if (now - state.updated_at) <= self.timeout_sec:
                self._record(source.name, state.command, "Active priority source")
                return state.command

        zero = TwistCommand(0.0, 0.0)
        self._record("NONE", zero, "No active non-stale command")
        return zero

    def _record(self, source_name: str, command: TwistCommand, reason: str) -> None:
        ts = datetime.now(timezone.utc).isoformat()
        entry = CommandLogEntry(
            timestamp_utc=ts,
            selected_source=source_name,
            command=command,
            estop_latched=self._estop_latched,
            reason=reason,
        )
        self._log.append(entry)
        if len(self._log) > self._max_log_entries:
            self._log.pop(0)
