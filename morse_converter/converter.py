# SPDX-FileCopyrightText: 2026 Shota Fujii
# SPDX-License-Identifier: BSD-3-Clause

import rclpy
from rclpy.node import Node
from std_msgs.msg import String

codes = {"S": "...", "O": "---"}


class Converter(Node):
    def __init__(self):
        super().__init__("converter")
        self.pub = self.create_publisher(String, "morse", 10)
        self.sub = self.create_subscription(String, "text", self.cb, 10)

    def cb(self, msg):
        signals = []
        for c in msg.data:
            signals.append(codes[c])
        out = String()
        out.data = " ".join(signals)
        self.pub.publish(out)


def main():
    rclpy.init()
    node = Converter()
    rclpy.spin(node)
