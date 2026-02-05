from machine import Pin
import time

p = Pin(1, Pin.IN, Pin.PULL_DOWN)
while True:
    print(p.value())
    time.sleep(0.2)