#!/usr/bin/env python3

import rclpy
from rclpy.node import Node
from std_msgs.msg import Float32


class IsaacForcePublisher(Node):

    def __init__(self):
        super().__init__("isaac_force_publisher")

        self.publisher = self.create_publisher(
            Float32,
            "/contact_force",
            10,
        )

        self.timer = self.create_timer(0.02, self.publish_force)

        self.force = 0.0

    def set_force(self, value: float):
        self.force = float(value)

    def publish_force(self):
        msg = Float32()
        msg.data = self.force
        self.publisher.publish(msg)


def main():
    rclpy.init()

    node = IsaacForcePublisher()

    try:
        rclpy.spin(node)
    except KeyboardInterrupt:
        pass

    node.destroy_node()
    rclpy.shutdown()


if __name__ == "__main__":
    main()