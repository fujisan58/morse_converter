# SPDX-FileCopyrightText: 2026 Shota Fujii
# SPDX-License-Identifier: BSD-3-Clause

import rclpy
from rclpy.node import Node
from std_msgs.msg import Bool, String


class Blinker(Node):
    def __init__(self):
        super().__init__("blinker")
        self.steps = []
        self.pub = self.create_publisher(Bool, "light", 10)
        self.sub = self.create_subscription(String, "morse", self.cb, 10)
        self.timer = self.create_timer(0.2, self.tick)

    def cb(self, msg):
        for s in msg.data:
            if s == ".":
                self.steps += [True, False]
            elif s == "-":
                self.steps += [True, True, True, False]
            else:
                self.steps += [False, False]

    def tick(self):
        if self.steps:
            out = Bool()
            out.data = self.steps.pop(0)
            self.pub.publish(out)


def main():
    rclpy.init()
    node = Blinker()
    rclpy.spin(node)
