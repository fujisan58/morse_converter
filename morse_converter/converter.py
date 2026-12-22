# SPDX-FileCopyrightText: 2026 Shota Fujii
# SPDX-License-Identifier: BSD-3-Clause

import rclpy
from rclpy.node import Node
from std_msgs.msg import String

codes = {
    "A": ".-", "B": "-...", "C": "-.-.",
    "D": "-..", "E": ".", "F": "..-.",
    "G": "--.", "H": "....", "I": "..",
    "J": ".---", "K": "-.-", "L": ".-..",
    "M": "--", "N": "-.", "O": "---",
    "P": ".--.", "Q": "--.-", "R": ".-.",
    "S": "...", "T": "-", "U": "..-",
    "V": "...-", "W": ".--", "X": "-..-",
    "Y": "-.--", "Z": "--..",

    "0": "-----", "1": ".----", "2": "..---",
    "3": "...--", "4": "....-", "5": ".....",
    "6": "-....", "7": "--...", "8": "---..",
    "9": "----.",

    " ": "/"
}

class Converter(Node):
    def __init__(self):
        super().__init__("converter")
        self.pub = self.create_publisher(String, "morse", 10)
        self.sub = self.create_subscription(String, "text", self.cb, 10)

    def cb(self, msg):
        signals = []
        for c in msg.data.upper():
            if c in codes:
                signals.append(codes[c])
            else:
                self.get_logger().warning("Unknown character: %s" % c)
        out = String()
        out.data = " ".join(signals)
        self.pub.publish(out)


def main():
    rclpy.init()
    node = Converter()
    rclpy.spin(node)
