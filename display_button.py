from machine import Pin, SPI
from xglcd_font import XglcdFont
from ili9341 import Display, color565
import time

BLUEBUTTON = 0   # 青いボタンはGPIO 0を使う
BLACKBUTTON = 1  # 黒いボタンはGPIO 1を使う
EXTRABUTTON = 2  # 追加ボタンはGPIO 2を使う

DEBOUNCE_TICKS = 3  # 10ms * 3 = 30ms

blue_button = Pin(BLUEBUTTON, Pin.IN, Pin.PULL_UP)
black_button = Pin(BLACKBUTTON, Pin.IN, Pin.PULL_UP)
extra_button = Pin(EXTRABUTTON, Pin.IN, Pin.PULL_UP)

spi = SPI(0, baudrate=51200000, sck=Pin(6), mosi=Pin(7))
display = Display(spi, dc=Pin(15), cs=Pin(13), rst=Pin(14))
font = XglcdFont("fonts/Unispace12x24.c", 12, 24)

blue_stable = 0
black_stable = 0
extra_stable = 0
blue_on = False
black_on = False
extra_on = False
last_value = None


def show_value(value):
    display.clear()
    text = str(value)
    x = (display.width - font.width) // 2
    y = (display.height - font.height) // 2
    display.draw_text(x, y, text, font, color565(255, 255, 255))


show_value(0)
last_value = 0

while True:
    time.sleep_ms(10)

    if not blue_button.value():
        if blue_stable < DEBOUNCE_TICKS:
            blue_stable += 1
        if blue_stable == DEBOUNCE_TICKS and not blue_on:
            blue_on = True
            if last_value != 0:
                show_value(0)
                last_value = 0
    else:
        blue_stable = 0
        blue_on = False

    if not black_button.value():
        if black_stable < DEBOUNCE_TICKS:
            black_stable += 1
        if black_stable == DEBOUNCE_TICKS and not black_on:
            black_on = True
            if last_value != 1:
                show_value(1)
                last_value = 1
    else:
        black_stable = 0
        black_on = False

    if not extra_button.value():
        if extra_stable < DEBOUNCE_TICKS:
            extra_stable += 1
        if extra_stable == DEBOUNCE_TICKS and not extra_on:
            extra_on = True
            if last_value != -1:
                show_value(-1)
                last_value = -1
    else:
        extra_stable = 0
        extra_on = False
"""display_button.py の丁寧な説明を書きます。

全体の目的
ボタン（GPIO0/1/2）を押したときに、ILI9341ディスプレイに「0」「1」「-1」を表示します。PULL_UPを使うので、未押下=HIGH、押下=LOW です。

使うピン（配線）

ディスプレイ（ILI9341）
VCC → 3V3
GND → GND
CS → GP13
RESET → GP14
DC/RS → GP15
SDI(MOSI) → GP7
SCK → GP6
LED → 3V3
SDO → 未接続
ボタン
GPIO0 — ボタン — GND
GPIO1 — ボタン — GND
GPIO2 — ボタン — GND
各部の説明（コード順）
display_button.py

モジュール読み込み
from machine import Pin, SPI
GPIOとSPI通信を使うため。
from xglcd_font import XglcdFont
文字フォントを扱うため。
from ili9341 import Display, color565
ILI9341の描画用クラスと色変換関数。
import time
デバウンス用の待機に使う。
定数の定義
BLUEBUTTON = 0, BLACKBUTTON = 1, EXTRABUTTON = 2
ボタンに使うGPIO番号。
DEBOUNCE_TICKS = 3
10ms × 3回 = 30ms 以上連続で押されていると「本当に押された」と判定。
ボタン入力の初期化
Pin(..., Pin.IN, Pin.PULL_UP)
PULL_UPなので、未押下=1、押下=0。
ディスプレイの初期化
SPI(0, baudrate=51200000, sck=Pin(6), mosi=Pin(7))
SPI0を使い、SCK=GP6、MOSI=GP7。
Display(spi, dc=Pin(15), cs=Pin(13), rst=Pin(14))
ILI9341に必要な制御ピン。
Unispace12x24.c", 12, 24)
12×24のフォントを使用。
状態変数
blue_stable, black_stable
連続で押されている回数を数える（デバウンス用）。
blue_on, black_on
「今、押下中かどうか」のフラグ。
押しっぱなしでも1回しか反応させないため。
last_value
直前に表示した数字。
同じ値を再描画しないため。
表示関数 show_value(value)
display.clear()
画面を消去。
text = str(value)
表示する文字（"0" or "1"）。
x, y
画面中央に来るように座標を計算。
display.draw_text(...)
白色で文字を描画。
初期表示
show_value(0)
起動時は「0」を表示。
メインループ
time.sleep_ms(10)
10msごとのポーリング。
青ボタン
押されている間 blue_stable が増える
30ms連続で押され、かつ blue_on がFalseなら1回だけ発火
表示を「0」に更新
黒ボタン
同様に「1」を表示。
追加ボタン
同様に「-1」を表示。
なぜPULL_UPで反転判定？
PULL_UPでは「未押下=1、押下=0」なので、
if not button.value() で「押された」を検出しています。

必要なら、**「どの行が何をしているか」**レベルの逐語解説も書けます。"""
