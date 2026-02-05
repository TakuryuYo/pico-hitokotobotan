from machine import Pin, SPI
from ili9341 import Display, color565
import utime


def fill_screen(display, color):
    display.fill_rectangle(0, 0, display.width, display.height, color)


def main():
    print("check.py: start")
    spi = SPI(0, baudrate=12000000, sck=Pin(6), mosi=Pin(7))
    print("check.py: SPI init OK")
    display = Display(spi, dc=Pin(15), cs=Pin(13), rst=Pin(14))
    print("check.py: display init OK")

    # Basic color fill test
    print("check.py: fill red")
    fill_screen(display, color565(255, 0, 0))
    utime.sleep(0.5)
    print("check.py: fill green")
    fill_screen(display, color565(0, 255, 0))
    utime.sleep(0.5)
    print("check.py: fill blue")
    fill_screen(display, color565(0, 0, 255))
    utime.sleep(0.5)
    print("check.py: fill white")
    fill_screen(display, color565(255, 255, 255))
    utime.sleep(0.5)

    # Draw simple shapes and text to confirm SPI + control lines
    print("check.py: draw shapes/text")
    fill_screen(display, color565(0, 0, 0))
    display.draw_text8x8(10, 10, "ILI9341 OK", color565(255, 255, 0))
    display.draw_rectangle(5, 5, display.width - 10, display.height - 10,
                           color565(0, 255, 255))
    display.draw_circle(120, 160, 30, color565(255, 0, 255))
    print("check.py: done")


if __name__ == "__main__":
    main()
