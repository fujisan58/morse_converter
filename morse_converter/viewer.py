# SPDX-FileCopyrightText: 2026 Shota Fujii
# SPDX-License-Identifier: BSD-3-Clause

import rclpy
from rclpy.node import Node
from std_msgs.msg import Bool


class Viewer(Node):
    def __init__(self):
        super().__init__("viewer")
        self.sub = self.create_subscription(Bool, "light", self.cb, 10)

    def cb(self, msg):
        if msg.data:
            mark = "●"
        else:
            mark = "○"
        print("\r" + mark, end="", flush=True)


def main():
    rclpy.init()
    node = Viewer()
    rclpy.spin(node)
