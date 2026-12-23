#!/bin/bash
# SPDX-FileCopyrightText: 2026 Shota Fujii
# SPDX-License-Identifier: BSD-3-Clause

ng () {
    echo "NG: line $1"
    res=1
}

res=0
dir=~
[ "$1" != "" ] && dir="$1"
cd $dir/ros2_ws
source /opt/ros/jazzy/setup.bash
colcon build --packages-select morse_converter || exit 1
source install/setup.bash

# ノードを裏で起動する
timeout 100 ros2 run morse_converter converter 2> /tmp/node.log &
node=$!

# 文字を送り、返ってきた信号を表示する
convert () {
    timeout -k 1 10 ros2 topic echo --once --field data /morse std_msgs/msg/String > /tmp/morse.log &
    echo_pid=$!
    timeout -k 1 10 ros2 topic pub -r 2 /text std_msgs/msg/String "data: '$1'" > /dev/null &
    pub_pid=$!
    wait $echo_pid
    kill $pub_pid
    wait $pub_pid
    head -n 1 /tmp/morse.log
}

out=$(convert "SOS")
[ "$out" = "... --- ..." ] || ng "$LINENO"

out=$(convert "sos")
[ "$out" = "... --- ..." ] || ng "$LINENO"

out=$(convert "2026")
[ "$out" = "..--- ----- ..--- -...." ] || ng "$LINENO"

out=$(convert "A?B")
[ "$out" = ".- -..." ] || ng "$LINENO"

out=$(convert "SOS")
[ "$out" = "... --- ..." ] || ng "$LINENO"

out=$(convert "HELLO WORLD")
[ "$out" = ".... . .-.. .-.. --- / .-- --- .-. .-.. -.." ] || ng "$LINENO"

# 3つのノードをつないで、点滅を確かめる
timeout 60 ros2 run morse_converter viewer > /tmp/viewer.log 2>&1 &
viewer=$!
timeout 60 ros2 run morse_converter blinker 2> /tmp/blinker.log &
blinker=$!
sleep 5
timeout -k 1 10 ros2 topic pub --once -w 1 /text std_msgs/msg/String "data: A" > /dev/null
sleep 3
out=$(tr -d '\r' < /tmp/viewer.log)
[ "$out" = "●○●●●○" ] || ng "$LINENO"
kill $viewer $blinker

kill $node
[ "$res" = 0 ] && echo OK
exit $res
