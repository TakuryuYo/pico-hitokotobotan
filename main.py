from machine import Pin, SPI
from xglcd_font import XglcdFont
from ili9341 import Display, color565
import utime

pin = Pin("LED", Pin.OUT)

spiMSP     = SPI(0, baudrate=51200000, sck=Pin(6), mosi=Pin(7))
display = Display(spiMSP, dc=Pin(15), cs=Pin(13), rst=Pin(14))
font    = XglcdFont("fonts/Unispace12x24.c", 12, 24)
x=255
y=0
z=255
for i in range(100):
    display.draw_text(10, 10, "Hello world", font,color565(x, y, z))
    display.scroll(i)
    utime.sleep(0.002)
display.draw_text(10, 10, "Hello minasan", font,color565(200, 100, 25))
display.draw_circle(50, 90, 30, color565(0, 255, 223))
display.fill_rectangle(120, 100, 80, 50, color565(128, 200, 255))
display.draw_text8x8(40,40,"Hello world",color565(211,200,50))
def clup():
    utime.sleep(10)
    display.clear()
clup()
