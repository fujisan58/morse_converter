# morse_converter

[![test](https://github.com/fujisan58/morse_converter/actions/workflows/test.yml/badge.svg)](https://github.com/fujisan58/morse_converter/actions/workflows/test.yml)

入力された英字や数字をモールス信号に変換するROS 2パッケージです。変換した信号と、それに合わせたライトの点滅をトピックに送信します。

画面や音声を使わずに、ライトの点滅で文字情報を伝えたいときに役立ちます。

## ノード

### converter

このノードは、`/text`トピックから文字列を受信し、モールス信号に変換して`/morse`トピックに送信します。

| トピック | 型 | 方向 | 内容 |
| --- | --- | --- | --- |
| `/text` | `std_msgs/msg/String` | サブスクライブ | 変換前の文字列 |
| `/morse` | `std_msgs/msg/String` | パブリッシュ | 変換後のモールス信号 |

変換の決まりは次のとおりです。

- 英字A〜Zと数字0〜9を変換する
- 小文字が来たときは大文字に変換する
- 文字の間は半角スペース、単語の間は`/`で区切る
- 使えない文字が来たときは警告を表示して無視する

### blinker

このノードは、`/morse`トピックから受け取ったモールス信号を点滅信号に変換します。変換した点灯・消灯の状態を`/light`トピックに送信します。

| トピック | 型 | 方向 | 内容 |
| --- | --- | --- | --- |
| `/morse` | `std_msgs/msg/String` | サブスクライブ | 変換後のモールス信号 |
| `/light` | `std_msgs/msg/Bool` | パブリッシュ | 点灯なら`true`、消灯なら`false` |

点滅の長さは次のとおりです。

- `.`は0.2秒、`-`は0.6秒点灯する
- 文字の間は0.6秒、単語の間は1.4秒消灯する

### viewer

このノードは、`/light`トピックから受け取った点灯・消灯の状態を画面に表示します。点灯時は`●`、消灯時は`○`で表します。

| トピック | 型 | 方向 | 内容 |
| --- | --- | --- | --- |
| `/light` | `std_msgs/msg/Bool` | サブスクライブ | 点灯なら`true`、消灯なら`false` |

## 使い方

端末を3つ使います。

端末1でノードを起動します。

```bash
$ ros2 run morse_converter converter
```

端末2で変換結果を表示します。

```bash
$ ros2 topic echo /morse
```

端末3で文字を送ります。

```bash
$ ros2 topic pub --once /text std_msgs/msg/String "data: SOS"
```

端末2に次のように表示されます。

```
data: '... --- ...'
---
```

### 点滅を表示する

`converter`を起動したまま、別の端末で`blinker`を起動します。

```bash
$ ros2 run morse_converter blinker
```

さらに別の端末で`viewer`を起動します。

```bash
$ ros2 run morse_converter viewer
```

文字を送ると、`viewer`の端末で`●`と`○`が交互に表示され、SOSのモールス信号に合わせて点滅して見えます。

```bash
$ ros2 topic pub --once /text std_msgs/msg/String "data: SOS"
```

## 動作環境

- Ubuntu 24.04
- ROS 2 Jazzy

## ライセンス

- このパッケージは、BSD-3-Clauseライセンスの下で公開されています。詳細は[LICENSE](LICENSE)を参照してください。
- © 2026 Shota Fujii
