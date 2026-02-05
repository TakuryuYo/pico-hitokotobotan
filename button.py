"""
入力設定
Pin.PULL_UP なので、未押下は value() == 1、押下は value() == 0。
だから判定は if not blue_button.value(): のように反転しています。

チャタリング対策（デバウンス）
DEBOUNCE_TICKS = 3 で、10ms × 3回連続で押されているときだけ「本当に押された」と判定します。
これで押していないのに反応するのを減らします。

押下の検出方法
button_blue_on / button_black_on は「今押されているか」のフラグ。
これがあることで、押しっぱなしでも1回だけ出力します（連打防止）。

出力内容
青ボタン: "tamanegi" を1文字ずつ順番に出力
黒ボタン: "TAMANEGI" を一括出力"""
from machine import Pin
import time

BUTTON = 2   # ボタンはGPIO 2を使う (GNDに接続)

button_on = False   # ボタン押下状態の保存

DEBOUNCE_TICKS = 3  # 10ms * 3 = 30ms
stable_count = 0

# NOTE: 環境に合わせてHID実装に差し替える
try:
    import sys

    def send_char(byte_val):
        sys.stdout.write(chr(byte_val))

    def send_string(text):
        sys.stdout.write(text)
        sys.stdout.write("\n")
except Exception:

    def send_char(byte_val):
        pass

    def send_string(text):
        pass


button = Pin(BUTTON, Pin.IN, Pin.PULL_UP)


while True:
    time.sleep_ms(10)

    # ボタンが押されたら "DaIsUkI" を出力
    if not button.value():
        if stable_count < DEBOUNCE_TICKS:
            stable_count += 1
        if stable_count == DEBOUNCE_TICKS and not button_on:
            button_on = True
            send_string("DaIsUkI")
    else:
        stable_count = 0
        button_on = False
