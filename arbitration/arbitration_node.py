"""ROS 2 wrapper node for the SAHARA PriorityMultiplexer."""

from __future__ import annotations

from typing import Optional

from .multiplexer import CommandSource, PriorityMultiplexer, TwistCommand

try:
    import rclpy
    from rclpy.node import Node
    from geometry_msgs.msg import Twist

    ROS2_AVAILABLE = True
except ImportError:  # pragma: no cover - allows unit testing without ROS 2
    ROS2_AVAILABLE = False
    Node = object  # type: ignore[assignment,misc]
    Twist = object  # type: ignore[assignment,misc]


class ArbitrationNode(Node):  # type: ignore[misc]
    """Subscribes to tiered cmd_vel topics and publishes arbitrated /cmd_vel."""

    def __init__(self, timeout_sec: float = 0.5, publish_rate_hz: float = 20.0) -> None:
        if not ROS2_AVAILABLE:
            raise RuntimeError("rclpy / geometry_msgs not available in this environment")
        super().__init__("sahara_arbitration_node")
        self.mux = PriorityMultiplexer(timeout_sec=timeout_sec)

        self._pub = self.create_publisher(Twist, "/cmd_vel", 10)
        self.create_subscription(Twist, "/cmd_vel/estop", self._on_estop, 10)
        self.create_subscription(Twist, "/cmd_vel/joystick", self._on_joystick, 10)
        self.create_subscription(Twist, "/cmd_vel/fsm", self._on_fsm, 10)
        self.create_subscription(Twist, "/cmd_vel/nav", self._on_nav, 10)

        self.create_timer(1.0 / publish_rate_hz, self._publish_arbitrated)

    @staticmethod
    def _to_cmd(msg: Twist) -> TwistCommand:
        return TwistCommand(linear_x=float(msg.linear.x), angular_z=float(msg.angular.z))

    def _on_estop(self, msg: Twist) -> None:
        self.mux.submit(CommandSource.ESTOP, self._to_cmd(msg))

    def _on_joystick(self, msg: Twist) -> None:
        self.mux.submit(CommandSource.MANUAL_JOYSTICK, self._to_cmd(msg))

    def _on_fsm(self, msg: Twist) -> None:
        self.mux.submit(CommandSource.MODE_FSM, self._to_cmd(msg))

    def _on_nav(self, msg: Twist) -> None:
        self.mux.submit(CommandSource.AUTONOMOUS_NAV, self._to_cmd(msg))

    def _publish_arbitrated(self) -> None:
        cmd = self.mux.select()
        out = Twist()
        out.linear.x = cmd.linear_x
        out.angular.z = cmd.angular_z
        self._pub.publish(out)


def main(args: Optional[list] = None) -> None:  # pragma: no cover
    if not ROS2_AVAILABLE:
        raise RuntimeError("rclpy is required to run ArbitrationNode")
    rclpy.init(args=args)
    node = ArbitrationNode()
    try:
        rclpy.spin(node)
    finally:
        node.destroy_node()
        rclpy.shutdown()


if __name__ == "__main__":  # pragma: no cover
    main()
