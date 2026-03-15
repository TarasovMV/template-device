from machine import Pin
from time import sleep

from globals import BLINK_COUNT, BLINK_DELAY, LED_PIN


# Controls the onboard LED used for startup indication.
class LedController:
    def __init__(self, pin=LED_PIN, count=BLINK_COUNT, delay=BLINK_DELAY):
        self.pin = pin
        self.count = count
        self.delay = delay
        self.led = Pin(self.pin, Pin.OUT)

    # Blink the LED a fixed number of times after boot.
    def blink_startup(self):
        for _ in range(self.count):
            self.led.on()
            sleep(self.delay)
            self.led.off()
            sleep(self.delay)
