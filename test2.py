from machine import Pin, SPI
from xglcd_font import XglcdFont
from ili9341 import Display, color565
import utime
spiMSP     = SPI(0, baudrate=51200000, sck=Pin(6), mosi=Pin(7))
display = Display(spiMSP, dc=Pin(15), cs=Pin(13), rst=Pin(14))
font    = XglcdFont("20260116-Hitokoto-button/fonts/Unispace12x24.c", 12, 24)
a=[
    [45, 46, 124],  #ブルー
    [7,8,95],      
    [214,152,17],  # 黄色
    [214,17,17],
    [17,214,188],
    [16,231,113],
    [211,240,50]
    ]
for i in range(7):
    x,y,z=a[i]
    display.fill_rectangle(i*30,i*40, 30, 40, color565(x, y, z))
    utime.sleep_ms(500)
display.draw_hline( 0, 200, 100, 1265)  #カラーは数値でもOK
x,y,z=a[6]
display.fill_rectangle(20,10, 30, 30, color565(x, y, z))
def clup_12():
    utime.sleep(12)
    display.clear()
clup_12()   
