from datetime import datetime
import pytest

from arbitration import CommandSource, PriorityMultiplexer, TwistCommand


class FakeClock:
    def __init__(self, start: float = 100.0) -> None:
        self.now = start

    def __call__(self) -> float:
        return self.now

    def advance(self, seconds: float) -> None:
        self.now += seconds


def test_priority_override_order():
    clock = FakeClock()
    mux = PriorityMultiplexer(timeout_sec=0.5, clock=clock)

    nav_cmd = TwistCommand(linear_x=0.4, angular_z=0.1)
    fsm_cmd = TwistCommand(linear_x=0.2, angular_z=0.0)
    joy_cmd = TwistCommand(linear_x=-0.5, angular_z=0.3)

    mux.submit(CommandSource.AUTONOMOUS_NAV, nav_cmd)
    assert mux.select() == nav_cmd

    mux.submit(CommandSource.MODE_FSM, fsm_cmd)
    assert mux.select() == fsm_cmd

    mux.submit(CommandSource.MANUAL_JOYSTICK, joy_cmd)
    assert mux.select() == joy_cmd

    # E-stop overrides everything with zero velocity
    mux.submit(CommandSource.ESTOP, TwistCommand(linear_x=9.9, angular_z=9.9))
    assert mux.estop_latched is True
    assert mux.select() == TwistCommand(0.0, 0.0)


def test_stale_command_fallback():
    clock = FakeClock()
    mux = PriorityMultiplexer(timeout_sec=0.5, clock=clock)

    joy_cmd = TwistCommand(linear_x=0.6, angular_z=0.0)
    nav_cmd = TwistCommand(linear_x=0.3, angular_z=0.2)

    mux.submit(CommandSource.MANUAL_JOYSTICK, joy_cmd)
    clock.advance(0.4)
    mux.submit(CommandSource.AUTONOMOUS_NAV, nav_cmd)

    # At t+0.4s joystick is still fresh
    assert mux.select() == joy_cmd

    # Advance 0.2s -> joystick is 0.6s old (stale), nav is 0.2s old (fresh)
    clock.advance(0.2)
    assert mux.select() == nav_cmd

    # Advance another 0.4s -> nav is now 0.6s old (stale) -> safe zero
    clock.advance(0.4)
    assert mux.select() == TwistCommand(0.0, 0.0)


def test_estop_latch_and_reset():
    clock = FakeClock()
    mux = PriorityMultiplexer(timeout_sec=1.0, clock=clock)

    joy_cmd = TwistCommand(linear_x=0.5, angular_z=-0.2)
    mux.submit(CommandSource.MANUAL_JOYSTICK, joy_cmd)
    mux.submit(CommandSource.ESTOP, TwistCommand(0.0, 0.0))

    # Even after timeout passes, E-stop stays latched until explicit reset
    clock.advance(5.0)
    assert mux.estop_latched is True
    assert mux.select() == TwistCommand(0.0, 0.0)

    mux.reset_estop()
    assert mux.estop_latched is False

    # Old joystick command was stale, so output is zero until a fresh command arrives
    assert mux.select() == TwistCommand(0.0, 0.0)

    mux.submit(CommandSource.MANUAL_JOYSTICK, joy_cmd)
    assert mux.select() == joy_cmd


def test_timestamped_audit_log():
    clock = FakeClock()
    mux = PriorityMultiplexer(timeout_sec=0.5, clock=clock)

    mux.submit(CommandSource.AUTONOMOUS_NAV, TwistCommand(0.25, 0.0))
    mux.select()
    mux.submit(CommandSource.ESTOP, TwistCommand(0.0, 0.0))
    mux.select()

    entries = mux.log
    assert len(entries) == 2
    assert entries[0].selected_source == "AUTONOMOUS_NAV"
    assert entries[0].estop_latched is False
    assert entries[1].selected_source == "ESTOP"
    assert entries[1].estop_latched is True
    for entry in entries:
        # Must parse as valid ISO-8601 UTC timestamp
        parsed = datetime.fromisoformat(entry.timestamp_utc)
        assert parsed.tzinfo is not None


def test_invalid_timeout_raises():
    with pytest.raises(ValueError):
        PriorityMultiplexer(timeout_sec=0.0)
